#!/usr/bin/env python3
"""Generate the SVG figures for The "Pro Enough" Guide to Wilderness Survival.

Run from the repository root:
    python3 figures/make_figures.py
Plain Python, no dependencies. Every figure is hand-built SVG with text kept as text.
"""
from __future__ import annotations

from pathlib import Path

OUT = Path(__file__).resolve().parent

INK = "#0f172a"
MUTED = "#475569"
BORDER = "#cbd5e1"
SURFACE = "#f8fafc"
WHITE = "#ffffff"
BLUE = "#2563eb"
BLUE_SOFT = "#eff6ff"
RED = "#dc2626"
RED_SOFT = "#fef2f2"
GREEN = "#16a34a"
GREEN_SOFT = "#f0fdf4"
AMBER = "#d97706"
AMBER_SOFT = "#fffbeb"
BROWN = "#92400e"
BROWN_SOFT = "#fef3c7"

FONT = 'font-family="Helvetica, Arial, sans-serif"'


def wrap(w: int, h: int, body: list[str]) -> str:
    defs = "".join(
        f'<marker id="a-{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" '
        f'orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="{c}"/></marker>'
        for n, c in (("ink", INK), ("red", RED), ("blue", BLUE), ("green", GREEN), ("amber", AMBER))
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">\n'
        f"<defs>{defs}</defs>\n"
        f'<rect x="0" y="0" width="{w}" height="{h}" fill="{WHITE}"/>\n' + "\n".join(body) + "\n</svg>\n"
    )


def t(x, y, s, size=13, color=INK, anchor="middle", weight="400", italic=False):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" {FONT} font-size="{size}" '
            f'font-weight="{weight}" fill="{color}"{st}>{s}</text>')


def box(x, y, w, h, fill, stroke, rx=8, sw=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def arrow(x1, y1, x2, y2, color="ink", sw=2, dash=""):
    col = {"ink": INK, "red": RED, "blue": BLUE, "green": GREEN, "amber": AMBER}[color]
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{col}" stroke-width="{sw}"{d} '
            f'marker-end="url(#a-{color})"/>')


def person(cx, top, color=INK, sw=3):
    """Simple standing stick figure, head top at `top`, about 110 px tall."""
    return "\n".join([
        f'<circle cx="{cx}" cy="{top+12}" r="12" fill="none" stroke="{color}" stroke-width="{sw}"/>',
        f'<line x1="{cx}" y1="{top+24}" x2="{cx}" y2="{top+70}" stroke="{color}" stroke-width="{sw}"/>',
        f'<line x1="{cx}" y1="{top+36}" x2="{cx-24}" y2="{top+60}" stroke="{color}" stroke-width="{sw}"/>',
        f'<line x1="{cx}" y1="{top+36}" x2="{cx+24}" y2="{top+60}" stroke="{color}" stroke-width="{sw}"/>',
        f'<line x1="{cx}" y1="{top+70}" x2="{cx-18}" y2="{top+110}" stroke="{color}" stroke-width="{sw}"/>',
        f'<line x1="{cx}" y1="{top+70}" x2="{cx+18}" y2="{top+110}" stroke="{color}" stroke-width="{sw}"/>',
    ])


# ---------------------------------------------------------------- Figure 1
def fig01_heat_loss() -> str:
    w, h = 760, 400
    b = []
    # ground
    b.append(f'<rect x="0" y="300" width="{w}" height="100" fill="{BROWN_SOFT}"/>')
    b.append(f'<line x1="0" y1="300" x2="{w}" y2="300" stroke="{BROWN}" stroke-width="2"/>')
    b.append(t(700, 385, "cold, wet ground", 12, BROWN, "end", italic=True))
    # seated person (sitting on ground)
    cx = 380
    b.append(f'<circle cx="{cx}" cy="150" r="20" fill="{RED_SOFT}" stroke="{INK}" stroke-width="3"/>')
    b.append(f'<line x1="{cx}" y1="170" x2="{cx}" y2="250" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<line x1="{cx}" y1="190" x2="{cx+40}" y2="230" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<line x1="{cx}" y1="190" x2="{cx-40}" y2="230" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<polyline points="{cx},250 {cx+60},255 {cx+90},298" fill="none" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<polyline points="{cx},250 {cx-55},262 {cx-80},298" fill="none" stroke="{INK}" stroke-width="4"/>')
    b.append(f'<ellipse cx="{cx}" cy="292" rx="70" ry="8" fill="{RED}" fill-opacity="0.18"/>')

    def card(x, y, title, line1, line2, color, soft):
        b.append(box(x, y, 210, 70, soft, color))
        b.append(t(x + 105, y + 22, title, 15, color, weight="700"))
        b.append(t(x + 105, y + 42, line1, 12, INK))
        b.append(t(x + 105, y + 59, line2, 12, MUTED))

    # Conduction (bottom center)
    card(275, 318, "Conduction", "heat flows into what you touch", "fix: pad, pack or branches under you", RED, RED_SOFT)
    b.append(arrow(cx, 296, cx, 316, "red", 3))
    # Convection (left)
    card(20, 60, "Convection", "wind strips your warm air layer", "fix: windproof shell, block wind", BLUE, BLUE_SOFT)
    for yy in (150, 180, 210):
        b.append(arrow(240, yy, 320, yy, "blue", 2.5))
    b.append(t(275, 140, "wind", 12, BLUE, italic=True))
    # Radiation (upper right)
    card(530, 40, "Radiation", "you glow infrared at the cold sky", "fix: roof, tree cover, reflective layer", AMBER, AMBER_SOFT)
    b.append(arrow(400, 135, 528, 90, "amber", 2.5, "6,4"))
    # Evaporation (right)
    card(530, 160, "Evaporation", "sweat and wet clothes pull heat", "fix: vent early, change to dry layers", GREEN, GREEN_SOFT)
    b.append(arrow(425, 205, 528, 195, "green", 2.5, "6,4"))
    # Respiration (upper left)
    card(20, 190, "Respiration", "every breath warms and wets cold air", "fix: buff or collar over mouth (small)", MUTED, SURFACE)
    b.append(arrow(358, 160, 232, 220, "ink", 2, "4,4"))
    return wrap(w, h, b)


# ---------------------------------------------------------------- Figure 2
def fig02_layers() -> str:
    w, h = 760, 350
    b = []
    layers = [
        ("Base layer", "wicks sweat off skin", "synthetic or wool; not cotton", BLUE, BLUE_SOFT),
        ("Insulation", "traps still air", "fleece, puffy, wool sweater", AMBER, AMBER_SOFT),
        ("Shell", "stops wind and rain", "rain jacket and pants", GREEN, GREEN_SOFT),
        ("Extras", "hat, gloves, dry socks", "small items, big payoff", RED, RED_SOFT),
    ]
    # concentric arcs representing layers around a body (left)
    cx, cy = 170, 175
    radii = [52, 80, 108, 134]
    cols = [BLUE, AMBER, GREEN, RED]
    for r, c in reversed(list(zip(radii, cols))):
        b.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{WHITE}" stroke="{c}" stroke-width="10" stroke-opacity="0.85"/>')
    b.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{RED_SOFT}" stroke="{INK}" stroke-width="2"/>')
    b.append(t(cx, cy - 2, "you", 14, INK, weight="700"))
    b.append(t(cx, cy + 15, "98.6 °F core", 11, MUTED))
    # table of layers (right)
    x0 = 340
    for i, (name, job, ex, c, soft) in enumerate(layers):
        y = 30 + i * 72
        b.append(box(x0, y, 400, 62, soft, c))
        b.append(f'<rect x="{x0}" y="{y}" width="12" height="62" rx="4" fill="{c}"/>')
        b.append(t(x0 + 28, y + 25, name, 15, c, "start", "700"))
        b.append(t(x0 + 150, y + 25, job, 13, INK, "start"))
        b.append(t(x0 + 150, y + 46, ex, 12, MUTED, "start"))
    b.append(t(170, 338, "Add and remove layers before you sweat or shiver.", 12, MUTED, italic=True))
    return wrap(w, h, b)


# ---------------------------------------------------------------- Figure 3
def fig03_debris_shelter() -> str:
    w, h = 760, 380
    b = []
    gy = 300
    b.append(f'<rect x="0" y="{gy}" width="{w}" height="{h-gy}" fill="{BROWN_SOFT}"/>')
    b.append(f'<line x1="0" y1="{gy}" x2="{w}" y2="{gy}" stroke="{BROWN}" stroke-width="2"/>')
    # debris mound (cross-section, end view)
    b.append(f'<path d="M 120 {gy} Q 380 -60 640 {gy} Z" fill="#d6c7a1" stroke="{BROWN}" stroke-width="2"/>')
    # inner frame (ribs)
    b.append(f'<path d="M 280 {gy} L 380 130 L 480 {gy}" fill="none" stroke="{BROWN}" stroke-width="7" stroke-linecap="round"/>')
    # inner cavity
    b.append(f'<path d="M 300 {gy} L 380 160 L 460 {gy} Z" fill="{WHITE}" stroke="{BROWN}" stroke-width="1.5"/>')
    # bed of debris inside
    b.append(f'<rect x="300" y="{gy-34}" width="160" height="34" fill="#e7d9b0" stroke="{BROWN}" stroke-width="1.5"/>')
    # person lying (end view: oval)
    b.append(f'<ellipse cx="380" cy="{gy-52}" rx="44" ry="20" fill="{RED_SOFT}" stroke="{INK}" stroke-width="2"/>')
    # dimension: debris thickness
    b.append(arrow(590, 175, 470, 175, "ink", 1.5))
    b.append(t(596, 170, "walls: arm-length thick", 13, INK, "start", "700"))
    b.append(t(596, 188, "more is better; it should", 12, MUTED, "start"))
    b.append(t(596, 204, "look far too big", 12, MUTED, "start"))
    # dimension: bed
    b.append(arrow(200, gy + 22, 305, gy - 14, "ink", 1.5))
    b.append(t(20, gy + 30, "bed: thick, dry debris", 13, INK, "start", "700"))
    b.append(t(20, gy + 47, "(compresses a lot)", 12, MUTED, "start"))
    # labels left
    b.append(arrow(150, 120, 350, 165, "ink", 1.5))
    b.append(t(20, 102, "ridgepole and ribs", 13, INK, "start", "700"))
    b.append(t(20, 118, "sturdy, dead, already down", 12, MUTED, "start"))
    b.append(arrow(150, 230, 330, 255, "ink", 1.5))
    b.append(t(20, 214, "inside: just big enough", 13, INK, "start", "700"))
    b.append(t(20, 230, "for your body (less air to heat)", 12, MUTED, "start"))
    b.append(t(470, 360, "End view. The insulation does the work, not the frame.", 13, BROWN, italic=True))
    return wrap(w, h, b)


# ---------------------------------------------------------------- Figure 4
def fig04_fuel_ladder() -> str:
    w, h = 760, 330
    b = []
    steps = [
        ("Tinder", "catches a spark or flame", "dry grass, birch bark, fatwood shavings,", "pitchy pine, cotton + petroleum jelly", 2, AMBER),
        ("Small kindling", "pencil-lead thin", "dead twigs that snap cleanly", "(gather two big handfuls)", 4, AMBER),
        ("Kindling", "pencil to finger thick", "standing dead, off the ground", "(gather an armload)", 9, BROWN),
        ("Fuel", "thumb to wrist thick", "split wood burns better than round", "(gather more than you think)", 20, BROWN),
    ]
    for i, (name, size, l1, l2, thick, c) in enumerate(steps):
        y = 30 + i * 72
        b.append(box(20, y, 720, 62, SURFACE, BORDER))
        b.append(t(36, y + 26, name, 15, c, "start", "700"))
        b.append(t(36, y + 46, size, 12, MUTED, "start"))
        # stick sample
        b.append(f'<line x1="210" y1="{y+31}" x2="380" y2="{y+31}" stroke="{c}" stroke-width="{thick}" stroke-linecap="round"/>')
        b.append(t(400, y + 26, l1, 12, INK, "start"))
        b.append(t(400, y + 44, l2, 12, MUTED, "start"))
    b.append(t(380, 322, "Snap test: if a stick bends instead of snapping, it is too wet to help yet.", 12, MUTED, italic=True))
    return wrap(w, h, b)


# ---------------------------------------------------------------- Figure 5
def fig05_ground_signals() -> str:
    w, h = 760, 250
    b = []
    items = [
        ("V", "Require assistance"),
        ("X", "Require medical", "assistance"),
        ("N", "No (negative)"),
        ("Y", "Yes (affirmative)"),
        ("arrow", "Proceeding in", "this direction"),
    ]
    for i, it in enumerate(items):
        x = 20 + i * 148
        b.append(box(x, 20, 136, 210, SURFACE, BORDER))
        cx, cy = x + 68, 100
        sw = 12
        c = RED if it[0] in ("V", "X") else BLUE
        if it[0] == "V":
            b.append(f'<polyline points="{cx-38},{cy-50} {cx},{cy+45} {cx+38},{cy-50}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif it[0] == "X":
            b.append(f'<line x1="{cx-38}" y1="{cy-48}" x2="{cx+38}" y2="{cy+45}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>')
            b.append(f'<line x1="{cx+38}" y1="{cy-48}" x2="{cx-38}" y2="{cy+45}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>')
        elif it[0] == "N":
            b.append(f'<polyline points="{cx-34},{cy+45} {cx-34},{cy-48} {cx+34},{cy+45} {cx+34},{cy-48}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
        elif it[0] == "Y":
            b.append(f'<polyline points="{cx-36},{cy-48} {cx},{cy} {cx+36},{cy-48}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
            b.append(f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy+45}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>')
        else:
            b.append(f'<line x1="{cx-44}" y1="{cy}" x2="{cx+40}" y2="{cy}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>')
            b.append(f'<polyline points="{cx+12},{cy-28} {cx+42},{cy} {cx+12},{cy+28}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
        b.append(t(cx, 182, it[1], 13, INK, weight="700"))
        if len(it) > 2:
            b.append(t(cx, 200, it[2], 13, INK, weight="700"))
    b.append(t(380, 246, "Make each symbol 10 ft (3 m) or larger, in strong contrast with the ground.", 12, MUTED, italic=True))
    return wrap(w, h + 6, b)


# ---------------------------------------------------------------- Figure 6
def fig06_scenario_map() -> str:
    # Loop walked counterclockwise (creek, climb, ridge, then down the west side heading
    # south), so the logging road forks to the RIGHT (west), outside the loop, and ends
    # well short of the creek. Ankle and night spot sit partway back up the road.
    w, h = 760, 420
    b = []
    b.append(box(10, 10, 740, 400, "#f7fbf4", BORDER))
    # contour-ish ridge lines
    for r in (60, 100, 140):
        b.append(f'<ellipse cx="460" cy="190" rx="{r+40}" ry="{r-20}" fill="none" stroke="#bfae8a" stroke-width="1.2"/>')
    b.append(t(460, 195, "Ridge", 12, BROWN, italic=True))
    # creek: down the west side, then along the south
    b.append(f'<path d="M 30 130 C 70 210 55 280 95 350 S 400 398 740 378" fill="none" stroke="{BLUE}" stroke-width="3"/>')
    b.append(t(700, 400, "creek", 12, BLUE, italic=True))
    # loop trail (solid)
    b.append(f'<path d="M 120 330 L 330 345 L 540 330 L 690 270 L 700 170 L 610 80 L 440 60 L 300 90 L 232 150 L 225 200 L 215 255 L 185 305 L 120 330" fill="none" stroke="{INK}" stroke-width="3"/>')
    # trailhead
    b.append(f'<rect x="109" y="319" width="22" height="22" fill="{GREEN}"/>')
    b.append(t(215, 362, "Trailhead (car)", 12, GREEN, weight="700"))
    # junction
    jx, jy = 225, 200
    b.append(f'<circle cx="{jx}" cy="{jy}" r="8" fill="{AMBER}" stroke="{INK}" stroke-width="1.5"/>')
    b.append(t(jx + 14, jy - 4, "Unsigned junction", 12, AMBER, "start", "700"))
    b.append(t(jx + 14, jy + 12, "4:40 p.m.", 12, MUTED, "start"))
    # wrong turn (dashed red): forks right (west), heads downhill, dead-ends above the creek
    b.append(f'<path d="M {jx} {jy} C 195 215 160 235 125 255" fill="none" stroke="{RED}" stroke-width="3" stroke-dasharray="8,5"/>')
    b.append(f'<path d="M 119 249 l 12 12 m 0 -12 l -12 12" stroke="{RED}" stroke-width="1.5"/>')
    b.append(t(138, 282, "Old logging road", 12, RED, "middle", "700"))
    b.append(t(138, 297, "(wrong turn, dead end)", 11, RED, "middle"))
    # injury and camp, partway back up the road
    b.append(f'<path d="M 166 222 l 12 12 m 0 -12 l -12 12" stroke="{RED}" stroke-width="3"/>')
    b.append(t(160, 216, "Ankle, 5:25 p.m.", 12, RED, "end"))
    b.append(f'<polygon points="181,207 191,190 201,207" fill="{AMBER}" stroke="{INK}" stroke-width="1.5"/>')
    b.append(t(150, 160, "Night spot", 12, INK, "end", "700"))
    b.append(arrow(152, 164, 184, 192, "ink", 1.2))
    # direction arrow (counterclockwise: east along the creek first)
    b.append(arrow(360, 368, 440, 362, "ink", 1.5))
    b.append(t(400, 385, "loop direction", 11, MUTED))
    # north arrow
    b.append(arrow(715, 110, 715, 50, "ink", 2))
    b.append(t(715, 42, "N", 14, INK, weight="700"))
    b.append(t(715, 130, "not to scale", 10, MUTED))
    b.append(t(470, 40, "Searchers' hasty route: the loop itself", 12, MUTED, italic=True))
    return wrap(w, h, b)


# ---------------------------------------------------------------- Figure 7
def fig07_cold_water() -> str:
    w, h = 760, 300
    b = []
    phases = [
        ("1 minute", "Cold shock", "Gasping, fast breathing.", "Float; calm your breathing.", RED, RED_SOFT, 20, 210),
        ("~10 minutes", "Useful movement", "Then hands and arms fail.", "Get out or secure yourself.", AMBER, AMBER_SOFT, 240, 240),
        ("~1 hour", "Hypothermia", "Core cools; consciousness fades.", "A life jacket keeps you afloat.", BLUE, BLUE_SOFT, 490, 250),
    ]
    for lab, name, l1, l2, c, soft, x, wd in phases:
        b.append(box(x, 40, wd, 120, soft, c))
        b.append(t(x + wd / 2, 70, lab, 18, c, weight="700"))
        b.append(t(x + wd / 2, 95, name, 14, INK, weight="700"))
        b.append(t(x + wd / 2, 118, l1, 11.5, INK))
        b.append(t(x + wd / 2, 136, l2, 11.5, MUTED))
    b.append(arrow(20, 185, 740, 185, "ink", 2))
    b.append(t(380, 205, "time in cold water (a memory aid, not a stopwatch)", 12, MUTED, italic=True))
    # HELP and huddle tips
    b.append(box(20, 222, 350, 64, SURFACE, BORDER))
    b.append(t(195, 245, "HELP (alone, in a life jacket)", 13, INK, weight="700"))
    b.append(t(195, 266, "knees to chest, arms crossed, stay still", 12, MUTED))
    b.append(box(390, 222, 350, 64, SURFACE, BORDER))
    b.append(t(565, 245, "Huddle (group, in life jackets)", 13, INK, weight="700"))
    b.append(t(565, 266, "sides pressed together, kids in the middle", 12, MUTED))
    return wrap(w, h, b)


def main() -> None:
    figs = {
        "fig01_heat_loss.svg": fig01_heat_loss(),
        "fig02_layers.svg": fig02_layers(),
        "fig03_debris_shelter.svg": fig03_debris_shelter(),
        "fig04_fuel_ladder.svg": fig04_fuel_ladder(),
        "fig05_ground_signals.svg": fig05_ground_signals(),
        "fig06_scenario_map.svg": fig06_scenario_map(),
        "fig07_cold_water.svg": fig07_cold_water(),
    }
    for name, svg in figs.items():
        (OUT / name).write_text(svg, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
