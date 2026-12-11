pragma Singleton
import QtQuick
import Quickshell

Singleton {
    // Surfaces
    readonly property color bar:      Qt.rgba(0x22/255, 0x22/255, 0x22/255, 0.6) // translucent bar background
    readonly property color surface:  "#171717"   // opaque cards/panels
    readonly property color overlay:  "#2a2a2a"   // selection, search fields, card borders
    readonly property color muted:    "#7d837d"   // dim labels, placeholders

    // Text
    readonly property color text:     "#ccd0cf"   // primary text

    // Workspaces
    readonly property color accent:     "#f25623" // active workspace pill, highlights, cursor
    readonly property color accentText: "#171717" // high-contrast text on top of accent
    readonly property color inactive:   "#959c95" // inactive workspace numbers

    // States
    readonly property color hover:    "#f0913a"   // hovered buttons/elements
    readonly property color red:      "#f25623"   // alerts, DND, critical notifications

    // Modules
    readonly property color clock:    "#b9b7a3"
    readonly property color wifi:     "#88a57d"
    readonly property color bt:       "#f89a57"
    readonly property color audio:    "#9cab76"

    // Font & Layout
    readonly property string fontName: "CaskaydiaMono Nerd Font Propo"
    readonly property int fontSize: 15
    readonly property int barHeight: 34
    readonly property string terminal: "kitty"
}
