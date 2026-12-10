pragma Singleton
import QtQuick
import Quickshell

Singleton {
    // Surfaces
    readonly property color bar:      Qt.rgba(0x1f/255, 0x1d/255, 0x2e/255, 0.6) // translucent bar background
    readonly property color surface:  "#191724"   // opaque cards/panels
    readonly property color overlay:  "#403d52"   // selection, search fields, card borders
    readonly property color muted:    "#6e6a86"   // dim labels, placeholders

    // Text
    readonly property color text:     "#e0def4"   // primary text

    // Workspaces
    readonly property color accent:     "#ebbcba" // active workspace pill, highlights, cursor
    readonly property color accentText: "#191724" // high-contrast text on top of accent
    readonly property color inactive:   "#908caa" // inactive workspace numbers

    // States
    readonly property color hover:    "#f6c177"   // hovered buttons/elements
    readonly property color red:      "#eb6f92"   // alerts, DND, critical notifications

    // Modules
    readonly property color clock:    "#f6c177"
    readonly property color wifi:     "#9ccfd8"
    readonly property color bt:       "#c4a7e7"
    readonly property color audio:    "#ebbcba"

    // Font & Layout
    readonly property string fontName: "CaskaydiaMono Nerd Font Propo"
    readonly property int fontSize: 15
    readonly property int barHeight: 34
    readonly property string terminal: "kitty"
}
