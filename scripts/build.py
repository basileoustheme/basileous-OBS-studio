#!/usr/bin/env python3
"""Generate the Basileous OBS Studio themes from the Basileous palette.

    python3 scripts/build.py

Writes themes/Basileous_Dark.ovt and themes/Basileous_Light.ovt.

Every colour starts from the 16 values in the Basileous specification
(https://basileous.com/spec/). OBS needs more steps than that (hover states,
borders, the shades of its colour families), and its theme parser only reads
solid #rrggbb or rgb() values, so the extra steps are solid blends of two
spec colours, e.g. "Muted at 30% over Stain". No new hues are introduced.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERSION = "1.0.0"

SPEC = {
    "dark": dict(
        darker="#0b0708", dark="#100a0b", stain="#150c0d", panel="#1e1214", oxblood="#3f1820",
        muted="#958a8c", soft="#d4cacc", text="#eee6e8",
        blood="#ff4d6d", ember="#ff8a4c", gold="#ffd166", absinthe="#a6f26b",
        glacier="#4de8e0", sapphire="#6cb6ff", amethyst="#b48cff", rose="#ff6ac1",
    ),
    "light": dict(
        darker="#e5dbdc", dark="#efe7e8", stain="#f8f3f3", panel="#fffbfb", oxblood="#f2d0d6",
        muted="#6f6466", soft="#3d3133", text="#1c1415",
        blood="#d6234a", ember="#b84a0a", gold="#946500", absinthe="#3f7d08",
        glacier="#087a75", sapphire="#1c66cc", amethyst="#7c4ddb", rose="#c2288a",
    ),
}


def mix(fg, bg, amount):
    """fg laid over bg at the given opacity, as a solid colour."""
    f = [int(fg[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(bg[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(x * amount + y * (1 - amount)):02x}" for x, y in zip(f, b))


def family(p, accent, light):
    """Six shades of one accent, 1 = lightest ... 6 = darkest, like OBS's own palette."""
    a = p[accent]
    if light:
        return [mix(a, p["stain"], 0.35), mix(a, p["stain"], 0.55), mix(a, p["stain"], 0.75),
                a, mix(a, p["text"], 0.8), mix(a, p["text"], 0.6)]
    return [a, mix(a, p["stain"], 0.8), mix(a, p["stain"], 0.65),
            mix(a, p["stain"], 0.5), mix(a, p["stain"], 0.35), mix(a, p["stain"], 0.22)]


def variables(variant):
    p, light = SPEC[variant], variant == "light"
    v = {}
    obs_families = dict(red="blood", yellow="gold", green="absinthe", teal="glacier",
                        blue="sapphire", purple="amethyst", pink="rose")
    for obs_name, spec_name in obs_families.items():
        for i, c in enumerate(family(p, spec_name, light), 1):
            v[f"{obs_name}{i}"] = c

    if light:
        v.update({
            "grey1": mix(p["muted"], p["stain"], 0.6), "grey2": p["panel"], "grey3": p["panel"],
            "grey4": p["stain"], "grey5": mix(p["dark"], p["stain"], 0.5), "grey6": p["dark"],
            "grey7": p["darker"], "grey8": mix(p["muted"], p["darker"], 0.15),
            "white1": p["panel"], "white2": p["stain"], "white3": p["dark"],
            "white4": p["darker"], "white5": mix(p["muted"], p["darker"], 0.4),
            "black1": p["text"], "black2": mix(p["soft"], p["text"], 0.5), "black3": p["soft"],
            "black4": mix(p["muted"], p["soft"], 0.5), "black5": p["muted"],
            "primary": p["oxblood"],
            "primary_light": mix(p["blood"], p["oxblood"], 0.15),
            "primary_lighter": p["blood"],
            "primary_dark": mix(p["blood"], p["oxblood"], 0.25),
            "primary_darker": mix(p["blood"], p["oxblood"], 0.4),
        })
    else:
        v.update({
            "grey1": mix(p["muted"], p["stain"], 0.45), "grey2": mix(p["muted"], p["stain"], 0.3),
            "grey3": mix(p["muted"], p["stain"], 0.18), "grey4": p["panel"],
            "grey5": mix(p["muted"], p["stain"], 0.06), "grey6": p["stain"],
            "grey7": p["dark"], "grey8": p["darker"],
            "white1": p["text"], "white2": p["soft"], "white3": mix(p["muted"], p["soft"], 0.33),
            "white4": mix(p["muted"], p["soft"], 0.66), "white5": p["muted"],
            "black1": p["darker"], "black2": p["dark"], "black3": mix(p["muted"], p["stain"], 0.18),
            "black4": mix(p["muted"], p["stain"], 0.35), "black5": mix(p["muted"], p["stain"], 0.55),
            "primary": p["oxblood"],
            "primary_light": mix(p["blood"], p["oxblood"], 0.25),
            "primary_lighter": p["blood"],
            "primary_dark": mix(p["oxblood"], p["stain"], 0.75),
            "primary_darker": mix(p["oxblood"], p["stain"], 0.5),
        })

    # Roles, following the spec: Stain for the main background, Dark for
    # side panels and window chrome, Darker for the deepest area (the preview),
    # Panel for inputs and popups, Oxblood for selection, Blood for focus.
    v.update({
        "bg_window": p["dark"],
        "bg_base": p["stain"],
        "bg_preview": p["darker"],
        "text": p["text"],
        "text_light": p["text"],
        "text_muted": p["muted"],
        "text_disabled": p["muted"],
        "text_inactive": p["soft"],
        "highlight_color": p["blood"],
        "border_color": p["panel"] if not light else p["darker"],
        "input_bg": p["panel"],
        "input_bg_hover": mix(p["muted"], p["panel"], 0.1),
        "input_bg_focus": p["panel"],
        "input_border": "var(--grey1)",
        "input_border_hover": p["muted"],
        "input_border_focus": p["blood"],
        "list_item_bg_selected": p["oxblood"],
        "list_item_bg_hover": "var(--grey3)" if not light else p["dark"],
        "button_bg": p["panel"],
        "button_bg_hover": "var(--grey3)" if not light else p["dark"],
        "button_bg_down": p["oxblood"],
        "button_bg_disabled": p["stain"],
        "button_border": "var(--grey1)" if light else p["panel"],
        "button_border_hover": p["muted"],
        "button_border_focus": p["blood"],
        "tab_bg": p["dark"],
        "tab_bg_hover": "var(--grey3)" if not light else p["darker"],
        "tab_bg_down": p["oxblood"],
        "tab_bg_disabled": p["dark"],
        "tab_border": p["panel"] if not light else p["darker"],
        "tab_border_hover": p["muted"],
        "tab_border_focus": p["blood"],
        "tab_border_selected": p["blood"],
        "separator_hover": p["blood"],
        "scrollbar_bg": p["stain"],
        "scrollbar_handle": mix(p["muted"], p["stain"], 0.25 if not light else 0.35),
        "scrollbar_hover": mix(p["muted"], p["stain"], 0.45 if not light else 0.55),
        "scrollbar_down": p["blood"],
        "scrollbar_border": p["stain"],
        # No rounded corners anywhere.
        "border_radius": "0px",
        "border_radius_small": "0px",
        "border_radius_large": "0px",
        "toggle_radius": "0px",
        # Qt palette
        "palette_window": p["dark"],
        "palette_base": p["stain"],
        "palette_highlight": p["oxblood"],
        "palette_highlightedText": p["text"],
        "palette_link": p["glacier"],
        "palette_linkVisited": p["glacier"],
    })
    return v


HEADER = """/* Basileous {title} for OBS Studio, version {version}
 *
 * https://basileous.com
 * https://github.com/basileoustheme/basileous-OBS-studio
 *
 * Generated by scripts/build.py from the Basileous specification. Do not edit
 * by hand: change the script and run it again.
 *
 * Install: put this file in your OBS themes folder, restart OBS, then choose
 * it under Settings > Appearance > Theme: Yami, Style: Basileous {title}.
 */
"""

# Extra rules. Variables cover almost everything; these only make the
# accent show where the variables alone leave it neutral.
RULES = """
/* Square everything, including inputs that set their own radius. */
QPushButton,
QToolButton,
QComboBox,
QLineEdit,
QSpinBox,
QDoubleSpinBox,
QTextEdit,
QPlainTextEdit,
QGroupBox,
QTabBar::tab,
QMenu,
QMenu::item,
QScrollBar::handle {
    border-radius: 0px;
}

/* Blood marks the selected tab and the main action buttons. */
QTabBar::tab:selected {
    border-bottom: 2px solid var(--primary_lighter);
}

.button-primary {
    border-color: var(--primary_lighter);
}

QGroupBox::title {
    color: var(--primary_lighter);
}
"""


def render(variant):
    title = variant.capitalize()
    light = variant == "light"
    out = [HEADER.format(title=title, version=VERSION)]
    out.append("@OBSThemeMeta {")
    out.append(f"    name: 'Basileous {title}';")
    out.append(f"    id: 'com.basileous.obs.{variant}';")
    # Light builds on Yami's own Light style, so it keeps the dark icons
    # that a light background needs.
    out.append(f"    extends: '{'com.obsproject.Yami.Light' if light else 'com.obsproject.Yami'}';")
    out.append("    author: 'Vasil Vasilev';")
    out.append(f"    dark: '{'false' if light else 'true'}';")
    out.append("}\n")
    out.append("@OBSThemeVars {")
    for k, val in variables(variant).items():
        out.append(f"    --{k}: {val};")
    out.append("}")
    out.append(RULES)
    return "\n".join(out)


def main():
    themes = ROOT / "themes"
    themes.mkdir(exist_ok=True)
    for variant in ("dark", "light"):
        path = themes / f"Basileous_{variant.capitalize()}.ovt"
        path.write_text(render(variant), encoding="utf-8")
        print(f"wrote {path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
