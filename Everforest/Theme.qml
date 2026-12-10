pragma Singleton
import QtQuick
import Quickshell

Singleton {
    // Surfaces
    readonly property color bar:      Qt.rgba(0x2d/255, 0x35/255, 0x3b/255, 0.6) // translucent bar background
    readonly property color surface:  "#232a2e"   // opaque cards/panels
    readonly property color overlay:  "#3d484d"   // selection, search fields, card borders
    readonly property color muted:    "#7a8478"   // dim labels, placeholders

    // Text
    readonly property color text:     "#d3c6aa"   // primary text

    // Workspaces
    readonly property color accent:     "#a7c080" // active workspace pill, highlights, cursor
    readonly property color accentText: "#232a2e" // high-contrast text on top of accent
    readonly property color inactive:   "#9da9a0" // inactive workspace numbers

    // States
    readonly property color hover:    "#e69875"   // hovered buttons/elements
    readonly property color red:      "#e67e80"   // alerts, DND, critical notifications

    // Modules
    readonly property color clock:    "#dbbc7f"
    readonly property color wifi:     "#83c092"
    readonly property color bt:       "#d699b6"
    readonly property color audio:    "#a7c080"

    // Font & Layout
    readonly property string fontName: "CaskaydiaMono Nerd Font Propo"
    readonly property int fontSize: 15
    readonly property int barHeight: 34
    readonly property string terminal: "kitty"
}
