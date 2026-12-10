# File formats

## Theme.qml (Quickshell)

Installed to `~/.config/quickshell/Theme.qml`; Quickshell hot-reloads when it changes.

Properties, in this order (all `readonly property`):

| Group | Property | Type | Role |
|---|---|---|---|
| Surfaces | `bar` | color via `Qt.rgba(r/255, g/255, b/255, 0.6)` | translucent bar background |
| | `surface` | color hex | opaque cards/panels |
| | `overlay` | color hex | selection, search fields, card borders |
| | `muted` | color hex | dim labels, placeholders |
| Text | `text` | color hex | primary text |
| Workspaces | `accent` | color hex | active workspace pill, highlights, cursor |
| | `accentText` | color hex | text drawn on top of `accent` |
| | `inactive` | color hex | inactive workspace numbers |
| States | `hover` | color hex | hovered buttons |
| | `red` | color hex | alerts, DND, critical notifications |
| Modules | `clock`, `wifi`, `bt`, `audio` | color hex | bar module glyph colors |
| Font/layout | `fontName` (string), `fontSize` (int, 15), `barHeight` (int, 34), `terminal` (string, "kitty") | | fixed |

Hard rules: same property set in every theme; hex in double quotes matching
`property color (\w+):\s*"(#[0-9a-fA-F]{6,8})"`; no property named `on[A-Z]...`;
no trailing space in `fontName`; file starts with `pragma Singleton`, imports `QtQuick` and `Quickshell`, root is `Singleton { }`.

## theme.conf (Kitty)

Installed to `~/.config/kitty/theme.conf`, applied live with `pkill -USR1 kitty`.
Standard Kitty `key value` lines: `foreground`, `background`, `selection_foreground`,
`selection_background`, `cursor`, `cursor_text_color`, `url_color`, `active_border_color`,
`inactive_border_color`, `color0` ... `color15`.

## border.lua (Hyprland)

Installed to `~/.config/hypr/theme.lua`, applied with `hyprctl eval "$(cat ~/.config/hypr/theme.lua)"`.
Generated as one line (ASSUMED format, confirm against the user's existing file):

```lua
hl.config({ general = { col = { active_border = "rgba(RRGGBBee)", inactive_border = "rgba(RRGGBBaa)" } } })
```
