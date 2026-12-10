# Palette JSON and token mapping

## Schema

```json
{
  "name": "TokyoNight",              // folder name, no spaces
  "bar": {"rgb": "#24283b", "alpha": 0.6},
  "tokens": {
    "surface": "#1a1b26", "overlay": "#292e42", "muted": "#565f89",
    "text": "#c0caf5",
    "accent": "#7aa2f7", "accentText": "#1a1b26", "inactive": "#9aa5ce",
    "hover": "#ff9e64", "red": "#f7768e",
    "clock": "#e0af68", "wifi": "#7dcfff", "bt": "#bb9af7", "audio": "#9ece6a"
  },
  "kitty": {
    "ansi": ["#15161e", "...", "(16 hex colors, color0..color15)"],
    "background": "#1a1b26",          // optional, defaults to tokens.surface
    "foreground": "#c0caf5",          // optional, defaults to tokens.text
    "selection_background": "#33467c",// optional, defaults to tokens.overlay
    "url_color": "#73daca"            // optional, defaults to ansi[6]
  },
  "border": {"active": "#7aa2f7", "inactive": "#414868"}  // optional: accent / overlay
}
```

The `//` comments above are explanatory only; real JSON files must not contain them. All hex values are `#RRGGBB`. See `assets/palettes/` for three complete examples.

## Mapping rules (from the scheme's own palette)

| Token | Take it from | Notes |
|---|---|---|
| `surface` | the darkest background shade | cards sit on top of wallpaper, so keep it opaque and deep |
| `bar` rgb | a slightly lighter background shade | it's drawn at 0.6 alpha, so it reads lighter/softer than surface |
| `overlay` | the selection / "bg highlight" shade | must be visibly lighter than `surface`; it draws borders and search fields |
| `muted` | the scheme's comment/grey | placeholder text, still legible |
| `text` | the scheme's main foreground | |
| `accent` | the scheme's signature color (blue for Tokyo Night, green for Gruvbox/Everforest) | the most prominent color |
| `accentText` | the darkest bg (usually = `surface`) | must contrast with `accent` (>= 4.5:1) |
| `inactive` | a dimmer foreground | readable on the bar, quieter than `text` |
| `hover` | the scheme's orange or yellow | warm, distinct from `accent` |
| `red` | the scheme's red | alerts, so keep it clearly red |
| `clock`, `wifi`, `bt`, `audio` | yellow, cyan/aqua, purple/magenta, green | one hue each so the bar modules are tell-apart at a glance |

## Light themes

Invert the logic: `surface` is the lightest shade, `text` is dark, and `accentText` is the light surface color (or white) on a saturated accent. Check contrast still passes.

## Generating a palette from a mood, color or image

1. Pick a base hue. Build the background ramp by keeping that hue at low saturation (S 10-25%) and stepping lightness: surface L ~8-10%, bar L ~12-15%, overlay L ~20-25%, muted L ~45%.
2. Text: near-white tinted toward the base hue (L ~85%), low saturation.
3. Accent: the base hue (or its complement) at S 45-65%, L 60-70%.
4. Fill ANSI colors with hue-spread colors at similar S and L so the terminal feels part of the same family; bright variants (8-15) slightly lighter.
5. Run the validator. Adjust lightness until contrast warnings clear.
