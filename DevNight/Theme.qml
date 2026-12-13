pragma Singleton
import QtQuick
import Quickshell

Singleton {
    // Surfaces
    property color bar: Qt.rgba(0x16/255, 0x16/255, 0x1e/255, 0.72)
    property string surface: "#1e2030"
    property string overlay: "#24283b"
    property string muted: "#414868"

    // Text
    property string text: "#c0caf5"

    // Workspaces
    property string accent: "#7aa2f7"
    property string accentText: "#16161e"
    property string inactive: "#565f89"

    // States
    property string hover: "#3b4261"
    property string red: "#f7768e"

    // Modules
    property string clock: "#7dcfff"
    property string wifi: "#9ece6a"
    property string bt: "#bb9af7"
    property string audio: "#e0af68"

    // Font & Layout
    property string fontName: "CaskaydiaMono Nerd Font Propo"
    property int fontSize: 15
    property int barHeight: 34
    property string terminal: "kitty"
}
