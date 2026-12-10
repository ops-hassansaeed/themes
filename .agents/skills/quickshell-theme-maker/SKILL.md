---
name: quickshell-theme-maker
description: Create complete themes for the user's Quickshell + Hyprland + Kitty desktop shell. A theme is a folder with Theme.qml (Quickshell colors), theme.conf (Kitty colors) and border.lua (Hyprland active/inactive border) that the in-shell theme switcher in ~/themes/ can apply. Use this skill whenever the user asks for a new theme, colorscheme, palette or "vibe" for their quickshell/hyprland/kitty setup, wants a known scheme ported (Tokyo Night, Gruvbox, Everforest, Catppuccin, Nord, Rosé Pine, Dracula, Kanagawa, etc.), wants a theme generated from a color, mood, wallpaper or image, or wants an existing theme fixed, checked or tweaked, even if they don't mention Theme.qml, theme.conf or border.lua by name.
---

# Quickshell Theme Maker

Builds the three-file theme folders consumed by the user's QML theme switcher (`switcher/ThemeSwitcher.qml`). One action in the shell applies all three files, so they have to agree with each other and must obey a strict contract. Breaking the contract can stop the whole shell from loading, because applying a theme overwrites the live `Theme.qml`.

## Workflow

1. **Pin down the palette.** Take it from the user's request:
   - Named scheme (Tokyo Night, Gruvbox, ...): use the scheme's official hex values. Look at `assets/palettes/*.json` first, since existing palettes show the expected mapping.
   - Mood, color or wallpaper: derive a coherent palette (see `references/token-mapping.md`). If an image is attached, sample its dominant colors and build around them.
   - Light vs dark: default to dark unless asked. Say which you chose.
   - Ask the user only when the request is truly ambiguous. A named scheme is not ambiguous. Choose a variant (e.g. Tokyo Night "night" vs "storm") and state it.
2. **Write a palette JSON** following `references/token-mapping.md` (schema and mapping rules are there). Save it as `<name>.json`.
3. **Generate the theme** with the bundled script rather than hand-writing the three files. Hand-writing is how contract violations sneak in.
   ```bash
   python scripts/make_theme.py palette.json --out /mnt/user-data/outputs/themes
   ```
   This writes `<Name>/Theme.qml`, `<Name>/theme.conf`, `<Name>/border.lua`, then runs the validator.
4. **Validate.** `python scripts/validate_theme.py <theme-dir>...` checks the contract and prints contrast warnings. Fix warnings by adjusting the palette and regenerating. Don't leave a theme whose text is hard to read.
5. **Deliver** the theme folder(s) (present the files). Tell the user: copy to `~/themes/`, which keys select them in the picker if relevant, and any judgment calls (variant chosen, accent choice).

For tweaks to an existing theme, edit the palette (or reconstruct one from the user's `Theme.qml`) and regenerate. Keep untouched tokens as they were.

## The contract (why it is strict)

Details are in `references/formats.md`. The short version:

- `Theme.qml` must define exactly the same properties as every other theme. Modules read them by name, so a missing or renamed one breaks a module.
- Color values are double-quoted 6- or 8-digit hex strings. The switcher builds its swatches with a regex that only matches that shape. `bar` is the one exception and uses `Qt.rgba(...)` so it can be translucent. It therefore gets no swatch, which is expected.
- Never name a property `on` + Capital (`onAccent`). QML treats it as a signal handler and the shell fails to start. This is why the token is `accentText`.
- `fontName` has no trailing space. `fontSize`, `barHeight` and `terminal` stay at the user's values unless they ask otherwise.

## Things I can't verify

`border.lua` syntax and the full set of Kitty keys the user wants were inferred, not copied from the user's setup. If the user has an existing `~/.config/hypr/theme.lua` or `~/.config/kitty/theme.conf`, ask to see it once, and adapt `scripts/make_theme.py` templates to match before generating more themes. Mention this uncertainty the first time you deliver a theme in a conversation.
