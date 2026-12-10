#!/usr/bin/env python3
"""Validate theme folders against the Quickshell Theme.qml contract.

Usage: python validate_theme.py <theme-dir> [<theme-dir> ...]
Exit code 1 on contract errors; contrast problems are warnings.
"""
import re, sys
from pathlib import Path

EXPECTED_PROPS = ["bar", "surface", "overlay", "muted", "text", "accent", "accentText",
                  "inactive", "hover", "red", "clock", "wifi", "bt", "audio",
                  "fontName", "fontSize", "barHeight", "terminal"]
COLOR_RX = re.compile(r'property color (\w+):\s*"(#[0-9a-fA-F]{6,8})"')
HEX_RX = re.compile(r"#[0-9a-fA-F]{6}\b")


def lum(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def check(d):
    errs, warns = [], []
    d = Path(d)
    for f in ("Theme.qml", "theme.conf", "border.lua"):
        if not (d / f).exists():
            errs.append(f"missing {f}")
    if errs:
        return errs, warns

    q = (d / "Theme.qml").read_text()
    if "pragma Singleton" not in q:
        errs.append("Theme.qml lacks `pragma Singleton`")
    props = re.findall(r"property \w+ (\w+):", q)
    if props != EXPECTED_PROPS:
        miss = [p for p in EXPECTED_PROPS if p not in props]
        extra = [p for p in props if p not in EXPECTED_PROPS]
        errs.append(f"property set/order differs from contract (missing {miss}, extra {extra})")
    for p in props:
        if re.match(r"on[A-Z]", p):
            errs.append(f"property `{p}` looks like a QML signal handler (on+Capital)")
    colors = dict(COLOR_RX.findall(q))
    for p in EXPECTED_PROPS[1:14]:
        if p not in colors:
            errs.append(f"`{p}` is not a double-quoted hex color matching the switcher regex")
    if not re.search(r"property color bar:\s*Qt\.rgba\(", q):
        errs.append("`bar` must use Qt.rgba(...)")
    m = re.search(r'fontName:\s*"([^"]*)"', q)
    if not m or m.group(1) != m.group(1).strip():
        errs.append("fontName missing or has stray whitespace")

    conf = (d / "theme.conf").read_text()
    for key in ["foreground", "background", "selection_background", "cursor"] + [f"color{i}" for i in range(16)]:
        if not re.search(rf"^{key}\s+#[0-9a-fA-F]{{6}}\s*$", conf, re.M):
            errs.append(f"theme.conf: `{key}` missing or malformed")

    lua = (d / "border.lua").read_text()
    if "active_border" not in lua or "inactive_border" not in lua:
        errs.append("border.lua must set active_border and inactive_border")

    # Contrast (warnings)
    if not errs:
        s, t, ac, at = colors["surface"], colors["text"], colors["accent"], colors["accentText"]
        for label, a, b, need in [
            ("text on surface", t, s, 7.0),
            ("accentText on accent", at, ac, 4.5),
            ("muted on surface", colors["muted"], s, 3.0),
            ("inactive on surface", colors["inactive"], s, 4.5),
            ("overlay vs surface (visible separation)", colors["overlay"], s, 1.15),
            ("red on surface", colors["red"], s, 3.0),
        ]:
            r = ratio(a[:7], b[:7])
            if r < need:
                warns.append(f"{label}: contrast {r:.2f} < {need}")
    return errs, warns


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    bad = False
    for d in sys.argv[1:]:
        errs, warns = check(d)
        status = "FAIL" if errs else ("ok (warnings)" if warns else "ok")
        print(f"{Path(d).name}: {status}")
        for e in errs:
            print(f"  ERROR  {e}")
        for w in warns:
            print(f"  warn   {w}")
        bad |= bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
