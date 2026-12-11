pragma Singleton
import QtQuick
import Quickshell

Singleton {
    // Surfaces
    readonly property color bar:      Qt.rgba(0x15/255, 0x0c/255, 0x0d/255, 0.6) // translucent bar background
    readonly property color surface:  "#100a0b"   // opaque cards/panels
    readonly property color overlay:  "#3f1820"   // selection, search fields, card borders
    readonly property color muted:    "#958a8c"   // dim labels, placeholders

    // Text
    readonly property color text:     "#eee6e8"   // primary text

    // Workspaces
    readonly property color accent:     "#ff4d6d" // active workspace pill, highlights, cursor
    readonly property color accentText: "#100a0b" // high-contrast text on top of accent
    readonly property color inactive:   "#d4cacc" // inactive workspace numbers

    // States
    readonly property color hover:    "#ff8a4c"   // hovered buttons/elements
    readonly property color red:      "#ff4d6d"   // alerts, DND, critical notifications

    // Modules
    readonly property color clock:    "#ffd166"
    readonly property color wifi:     "#4de8e0"
    readonly property color bt:       "#ff6ac1"
    readonly property color audio:    "#a6f26b"

    // Font & Layout
    readonly property string fontName: "CaskaydiaMono Nerd Font Propo"
    readonly property int fontSize: 15
    readonly property int barHeight: 34
    readonly property string terminal: "kitty"
}
