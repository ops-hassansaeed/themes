pragma Singleton
import QtQuick
import Quickshell

Singleton {
    // Surfaces
    readonly property color bar:      Qt.rgba(0x22/255, 0x2a/255, 0x30/255, 0.6) // translucent bar background
    readonly property color surface:  "#1a2125"   // opaque cards/panels
    readonly property color overlay:  "#3a4a55"   // selection, search fields, card borders
    readonly property color muted:    "#4a5568"   // dim labels, placeholders

    // Text
    readonly property color text:     "#c9d1d9"   // primary text

    // Workspaces
    readonly property color accent:     "#8fbc8f" // active workspace pill, highlights, cursor
    readonly property color accentText: "#1a2125" // high-contrast text on top of accent
    readonly property color inactive:   "#a8d8a8" // inactive workspace numbers

    // States
    readonly property color hover:    "#ffb74d"   // hovered buttons/elements
    readonly property color red:      "#e91e63"   // alerts, DND, critical notifications

    // Modules
    readonly property color clock:    "#ffb74d"
    readonly property color wifi:     "#4ecdc4"
    readonly property color bt:       "#b07cc6"
    readonly property color audio:    "#8fbc8f"

    // Font & Layout
    readonly property string fontName: "CaskaydiaMono Nerd Font Propo"
    readonly property int fontSize: 15
    readonly property int barHeight: 34
    readonly property string terminal: "kitty"
}
