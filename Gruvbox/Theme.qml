pragma Singleton
import QtQuick
import Quickshell

Singleton {
    // Surfaces
    readonly property color bar:      Qt.rgba(0x28/255, 0x28/255, 0x28/255, 0.6) // translucent bar background
    readonly property color surface:  "#1d2021"   // opaque cards/panels
    readonly property color overlay:  "#504945"   // selection, search fields, card borders
    readonly property color muted:    "#7c6f64"   // dim labels, placeholders

    // Text
    readonly property color text:     "#ebdbb2"   // primary text

    // Workspaces
    readonly property color accent:     "#b8bb26" // active workspace pill, highlights, cursor
    readonly property color accentText: "#1d2021" // high-contrast text on top of accent
    readonly property color inactive:   "#a89984" // inactive workspace numbers

    // States
    readonly property color hover:    "#fe8019"   // hovered buttons/elements
    readonly property color red:      "#fb4934"   // alerts, DND, critical notifications

    // Modules
    readonly property color clock:    "#fabd2f"
    readonly property color wifi:     "#8ec07c"
    readonly property color bt:       "#d3869b"
    readonly property color audio:    "#b8bb26"

    // Font & Layout
    readonly property string fontName: "CaskaydiaMono Nerd Font Propo"
    readonly property int fontSize: 15
    readonly property int barHeight: 34
    readonly property string terminal: "kitty"
}
