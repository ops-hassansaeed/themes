#!/usr/bin/env python3
"""Generate a Quickshell theme folder (Theme.qml, theme.conf, border.lua) from a palette JSON.

Usage: python make_theme.py palette.json [--out DIR]
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
TOKEN_ORDER = ["surface", "overlay", "muted", "text", "accent", "accentText",
               "inactive", "hover", "red", "clock", "wifi", "bt", "audio"]

QML = '''pragma Singleton
import QtQuick
import Quickshell

Singleton {{
    // Surfaces
    readonly property color bar:      Qt.rgba(0x{br}/255, 0x{bg}/255, 0x{bb}/255, {alpha}) // translucent bar background
    readonly property color surface:  "{surface}"   // opaque cards/panels
    readonly property color overlay:  "{overlay}"   // selection, search fields, card borders
    readonly property color muted:    "{muted}"   // dim labels, placeholders

    // Text
    readonly property color text:     "{text}"   // primary text

    // Workspaces
    readonly property color accent:     "{accent}" // active workspace pill, highlights, cursor
    readonly property color accentText: "{accentText}" // high-contrast text on top of accent
    readonly property color inactive:   "{inactive}" // inactive workspace numbers

    // States
    readonly property color hover:    "{hover}"   // hovered buttons/elements
    readonly property color red:      "{red}"   // alerts, DND, critical notifications

    // Modules
    readonly property color clock:    "{clock}"
    readonly property color wifi:     "{wifi}"
    readonly property color bt:       "{bt}"
    readonly property color audio:    "{audio}"

    // Font & Layout
    readonly property string fontName: "CaskaydiaMono Nerd Font Propo"
    readonly property int fontSize: 15
    readonly property int barHeight: 34
    readonly property string terminal: "kitty"
}}
'''


def fail(msg):
    sys.exit(f"error: {msg}")


def check_hex(label, v):
    if not isinstance(v, str) or not HEX.match(v):
        fail(f"{label} must be a #RRGGBB string, got {v!r}")
    return v.lower()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("palette")
    ap.add_argument("--out", default="themes")
    a = ap.parse_args()

    p = json.loads(Path(a.palette).read_text())
    name = p.get("name", "")
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
        fail("name must be letters/digits/-/_ (it becomes the folder name)")

    tok = p.get("tokens", {})
    missing = [t for t in TOKEN_ORDER if t not in tok]
    if missing:
        fail(f"tokens missing: {', '.join(missing)}")
    tok = {t: check_hex(f"tokens.{t}", tok[t]) for t in TOKEN_ORDER}

    bar = p.get("bar") or fail("bar {rgb, alpha} is required")
    brgb = check_hex("bar.rgb", bar.get("rgb"))
    alpha = float(bar.get("alpha", 0.6))
    if not 0 < alpha <= 1:
        fail("bar.alpha must be in (0, 1]")

    k = p.get("kitty", {})
    ansi = [check_hex(f"kitty.ansi[{i}]", c) for i, c in enumerate(k.get("ansi", []))]
    if len(ansi) != 16:
        fail("kitty.ansi needs exactly 16 colors (color0..color15)")
    kbg = check_hex("kitty.background", k.get("background", tok["surface"]))
    kfg = check_hex("kitty.foreground", k.get("foreground", tok["text"]))
    ksb = check_hex("kitty.selection_background", k.get("selection_background", tok["overlay"]))
    kurl = check_hex("kitty.url_color", k.get("url_color", ansi[6]))

    b = p.get("border", {})
    bact = check_hex("border.active", b.get("active", tok["accent"]))
    binact = check_hex("border.inactive", b.get("inactive", tok["overlay"]))

    d = Path(a.out) / name
    d.mkdir(parents=True, exist_ok=True)

    (d / "Theme.qml").write_text(QML.format(
        br=brgb[1:3], bg=brgb[3:5], bb=brgb[5:7], alpha=alpha, **tok))

    conf = [
        f"foreground            {kfg}",
        f"background            {kbg}",
        f"selection_foreground  {kfg}",
        f"selection_background  {ksb}",
        f"cursor                {kfg}",
        f"cursor_text_color     {kbg}",
        f"url_color             {kurl}",
        f"active_border_color   {bact}",
        f"inactive_border_color {binact}",
        "",
    ] + [f"color{i:<2} {c}" for i, c in enumerate(ansi)]
    (d / "theme.conf").write_text("\n".join(conf) + "\n")

    (d / "border.lua").write_text(
        'hl.config({ general = { col = { active_border = "rgba(%see)", '
        'inactive_border = "rgba(%saa)" } } })\n' % (bact[1:], binact[1:]))

    print(f"wrote {d}/ (Theme.qml, theme.conf, border.lua)")
    here = Path(__file__).parent
    sys.exit(subprocess.call([sys.executable, str(here / "validate_theme.py"), str(d)]))


if __name__ == "__main__":
    main()
