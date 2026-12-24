"""Sirf design: SVG, CSS aur pages. Game ka logic main.py mein hai."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "backend"))

import base64

import streamlit as st

from minimax import HUMAN, AI, EMPTY, check_winner


FAVICON = "data:image/svg+xml;base64," + base64.b64encode(
    b'<svg xmlns="http://www.w3.org/2000/svg" viewBox="68 12 56 56" fill="none" '
    b'stroke="#b260fb" stroke-width="4" stroke-linecap="round">'
    b'<path d="M77 21L89 33M89 21L77 33M96 16V63M71 40H121"/>'
    b'<circle cx="108" cy="27" r="7"/><circle cx="83" cy="52" r="7"/>'
    b'<circle cx="108" cy="52" r="7"/></svg>'
).decode()

def setup_page():
    st.set_page_config(
        page_title="Tic-Tac-Toe AI",
        page_icon=FAVICON,
        layout="wide",
        initial_sidebar_state="collapsed",
    )

    st.markdown("""
    <style>
    .stApp { background: #050515; }
    header, [data-testid="stHeader"] { background: transparent !important; }
    [data-testid="stDecoration"],
    [data-testid="stAppDeployButton"],
    [data-testid="stToolbarActions"],
    [data-testid="stMainMenu"] { display: none !important; }
    [data-stale="true"] { opacity: 1 !important; transition: none !important; }
    [data-testid="stStatusWidget"] { display: none !important; }
    .an, .ab, .hw { animation: pagein .2s ease-out; }
    @keyframes pagein { from { opacity: 0; } to { opacity: 1; } }
    </style>
    """, unsafe_allow_html=True)


MOBILE = (
    "(max-width:700px),(max-width:900px) and (orientation:portrait),"
    "(max-width:1000px) and (max-height:500px)"
)

FONT = "Inter,'Segoe UI',Arial,sans-serif"

ICONS = {
    "home":   "M3 16L17 4L31 16M7 13V30H14V21H20V30H27V13",
    "pad":    "M9 8H25C31 8 34 26 29 27C25 28 24 21 20 21H14C10 21 9 28 5 27C0 26 3 8 9 8ZM8 15H14M11 12V18M23 13h1M26 17h1",
    "layers": "M17 4L31 11L17 18L3 11ZM3 18L17 25L31 18M3 24L17 31L31 24",
    "bars":   "M4 30V21H10V30ZM14 30V13H20V30ZM24 30V4H30V30Z",
    "info":   "M17 3a14 14 0 1 0 .1 0M17 15V25M17 9v1",
    "gear":   "M14 3H20L21 8L25 10L30 8L33 14L29 17L33 21L30 26L25 25L21 27L20 32H14L13 27L9 25L4 26L1 21L5 17L1 14L4 8L9 10L13 8ZM17 12a5.5 5.5 0 1 0 .1 0",
    "redo":   "M29 14C26 3 9 3 5 15M29 5V14H20M5 20C8 31 25 31 29 19M5 29V20H14",
    "bulb":   "M11 24C2 16 7 6 17 6S32 16 23 24V28H11ZM13 33H21M17 0V2M2 7l3 2M32 7l-3 2",
    "user":   "M17 3a7 7 0 1 0 .1 0M4 32C4 16 30 16 30 32Z",
    "bot":    "M7 10H27Q31 10 31 14V27Q31 31 27 31H7Q3 31 3 27V14Q3 10 7 10M17 10V3M11 19h1M22 19h1M12 25H22M0 18V24M34 18V24",
    "target": "M29 12A14 14 0 1 1 22 5M23 14A7 7 0 1 1 18 10M17 17L30 4M26 2V8H32",
    "cup":    "M9 3H25V13C25 25 9 25 9 13ZM9 7H3C3 15 6 17 10 17M25 7H31C31 15 28 17 24 17M17 23V29M10 31H24",
    "play":   "M9 5L29 17L9 29Z",
}


def T(x, y, s, size=22, w=None, fill="#fff", weight=600, mid=False):
    fit    = f' textLength="{w}" lengthAdjust="spacingAndGlyphs"' if w else ""
    anchor = ' text-anchor="middle"' if mid else ""
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}"{fit}{anchor}>{s}</text>'


def R(x, y, w, h, r, fill, stroke="none", sw=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def P(d, color="#fff", sw=2.5, extra=""):
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def I(name, x, y, color="#fff", s=1, sw=2.5):
    return f'<g transform="translate({x} {y}) scale({s})">{P(ICONS[name], color, sw)}</g>'


def X(x, y, r, color, sw):
    return P(f"M{x-r} {y-r}L{x+r} {y+r}M{x+r} {y-r}L{x-r} {y+r}", color, sw)


def O(x, y, r, color, sw):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{color}" stroke-width="{sw}"/>'


def neon_o(x, y, r=33):
    return (f'<g opacity=".18">{O(x, y, r, "#19bfff", 28)}</g>'
            f'<g opacity=".4">{O(x, y, r, "#19bfff", 19)}</g>'
            + O(x, y, r, "#27cfff", 12)
            + O(x, y, r, "#d9faff", 4))


def logo_mark():
    return [
        X(83, 27, 6, "#c56bff", 4), O(108, 27, 7, "#c56bff", 4),
        O(83, 52, 7, "#c56bff", 4), O(108, 52, 7, "#c56bff", 4),
        P("M96 16V63M71 40H121", "#a855f7", 3),
    ]


def logo_parts():
    return logo_mark() + [T(139, 52, "Tic-Tac-Toe AI", 36, 224, weight=700)]


def nav_parts(page):
    spots  = {"home": (780, 120), "game": (912, 181), "analysis": (1124, 160),
              "about": (1304, 135), "settings": (1451, 160)}
    active = [R(spots[page][0], 16, spots[page][1], 48, 24, "url(#g)")] if page in spots else []
    return active + [
        I("home",  795, 23), T(838,  47, "Home",      21, 54),
        I("pad",   930, 23), T(974,  47, "Play Game", 21, 99),
        I("bars", 1137, 23), T(1182, 47, "Analysis",  21, 77),
        I("info", 1325, 23), T(1369, 47, "About",     21, 57),
        I("gear", 1468, 23), T(1512, 47, "Settings",  21, 77),
    ]


def img(parts, box, anchor, cls=""):
    x, y, w, h = box
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" font-family="{FONT}">'
        '<defs>'
        '<linearGradient id="g" x2="1" y2="1"><stop stop-color="#4f22d0"/><stop offset="1" stop-color="#a632e8"/></linearGradient>'
        '<filter id="f" x="-50%" y="-50%" width="200%" height="200%"><feDropShadow dx="0" dy="0" stdDeviation="6" flood-color="#b04cff"/></filter>'
        '</defs>'
        + "".join(parts) + "</svg>"
    )
    data = base64.b64encode(svg.encode()).decode()
    return f'<img class="g-{cls}" src="data:image/svg+xml;base64,{data}" style="position:fixed;{pos(x, y, w, h, anchor)}">'


def pos(x, y, w, h, anchor):
    left = {
        "L": f"calc({x}*var(--u))",
        "C": f"calc(50vw + {x-780}*var(--u))",
        "R": f"calc(100vw - {1672-x}*var(--u))",
    }[anchor]
    return f"left:{left};top:calc({y}*var(--u));width:calc({w}*var(--u));height:calc({h}*var(--u));"


def radio(y, label, w, on):
    dot = ('<circle cx="52" cy="%d" r="13" fill="#7b2ff0"/>'
           '<circle cx="52" cy="%d" r="4.5" fill="#fff"/>') % (y, y)
    return (dot if on else O(52, y, 12, "#8a86a8", 2)) + T(76, y+7, label, 21, w)


def T2(x, y, s, size, width, fill="#fff", weight=400):
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
        f'textLength="{width}" lengthAdjust="spacingAndGlyphs">{s}</text>'
    )

def rect(x, y, w, h, r, fill, stroke="none", sw=1.5):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def path(d, stroke, sw, fill="none", extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'

def neon(shape, color, core):
    return (
        f'<g stroke="{color}" filter="url(#glow)">{shape.format(w=17)}</g>'
        f'<g stroke="{core}">{shape.format(w=8)}</g>'
    )


def strike_parts():
    """Winning line: spark charges, comet slashes across, impact burst, X's flare."""
    x1, y1, x2, y2 = 1419, 209, 970, 547
    d = f"M{x1} {y1}L{x2} {y2}"

    css = (
        '<style>'
        '.sk *{animation-duration:4s;animation-iteration-count:infinite;animation-timing-function:linear}'
        '.sk .fill{transform-box:fill-box;transform-origin:center;opacity:0}'
        '.sk .beam{stroke-dasharray:100 100;animation-name:draw}'
        '@keyframes draw{0%,12%{stroke-dashoffset:100;opacity:0;animation-timing-function:cubic-bezier(.7,0,.2,1)}'
        '12.5%{opacity:1}30%,82%{stroke-dashoffset:0;opacity:1}94%,100%{stroke-dashoffset:0;opacity:0}}'
        '.sk .halo{animation-name:halo;opacity:0}'
        '@keyframes halo{0%,28%{opacity:0}32%{opacity:.9}45%,70%{opacity:.35}57%{opacity:.7}82%{opacity:.5}94%,100%{opacity:0}}'
        '.sk .head{animation-name:fly;opacity:0}'
        f'@keyframes fly{{0%,12%{{transform:translate(0,0);opacity:0;animation-timing-function:cubic-bezier(.7,0,.2,1)}}'
        f'12.5%{{opacity:1}}30%{{transform:translate({x2-x1}px,{y2-y1}px);opacity:1}}'
        f'36%,100%{{transform:translate({x2-x1}px,{y2-y1}px);opacity:0}}}}'
        '.sk .charge{animation-name:charge}'
        '@keyframes charge{0%{transform:scale(2.2);opacity:0}11%{transform:scale(.6);opacity:1}17%,100%{transform:scale(.2);opacity:0}}'
        '.sk .flash{animation-name:flash}'
        '@keyframes flash{0%,28%{transform:scale(.2);opacity:0}31%{transform:scale(1.5);opacity:1}45%,100%{transform:scale(.8);opacity:0}}'
        '.sk .ring{animation-name:ring}'
        '@keyframes ring{0%,29%{transform:scale(.1);opacity:0;animation-timing-function:ease-out}30%{opacity:1}48%,100%{transform:scale(1);opacity:0}}'
        '.sk .spark{stroke-dasharray:28 200;animation-name:spark;opacity:0}'
        '@keyframes spark{0%,29%{stroke-dashoffset:28;opacity:0;animation-timing-function:ease-out}31%{opacity:1}46%,100%{stroke-dashoffset:-100;opacity:0}}'
        '.sk .win{animation-name:win}'
        '@keyframes win{0%{transform:scale(1);opacity:0}5%{transform:scale(1.25);opacity:1}14%{transform:scale(1);opacity:.85}'
        '30%{transform:scale(1.08);opacity:1}46%{transform:scale(1);opacity:.8}60%,100%{transform:scale(1);opacity:0}}'
        '.sk .shine{stroke-dasharray:9 200;animation-name:shine;opacity:0}'
        '@keyframes shine{0%,42%{stroke-dashoffset:9;opacity:0}44%{opacity:1}'
        '68%{stroke-dashoffset:-100;opacity:1}69%,100%{stroke-dashoffset:-100;opacity:0}}'
        '@media(prefers-reduced-motion:reduce){.sk *{animation:none!important}.sk .beam{stroke-dasharray:none}}'
        '</style>'
    )

    defs = (
        '<defs>'
        f'<linearGradient id="skg" gradientUnits="userSpaceOnUse" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}">'
        '<stop stop-color="#ff5fd2"/><stop offset=".45" stop-color="#ffb830"/><stop offset="1" stop-color="#ffe27a"/>'
        '</linearGradient>'
        '<radialGradient id="skf"><stop stop-color="#fff"/><stop offset=".25" stop-color="#ffe9a8"/>'
        '<stop offset=".55" stop-color="#ffb830" stop-opacity=".55"/><stop offset="1" stop-color="#ffb830" stop-opacity="0"/>'
        '</radialGradient>'
        '</defs>'
    )

    def beam(color, width, cls="beam", extra=""):
        return path(d, color, width, extra=f'class="{cls}" pathLength="100" {extra}')

    def flare(x, y, r, cls):
        return f'<circle class="fill {cls}" cx="{x}" cy="{y}" r="{r}" fill="url(#skf)"/>'

    parts = [css, defs, '<g class="sk">']

    for n, a in enumerate([
        "M1336 215L1398 282M1412 212L1320 286",
        "M1162 345L1220 416M1237 345L1143 414",
        "M994 472L1048 546M1075 470L973 546",
    ]):
        parts.append(
            f'<g class="fill win" style="animation-delay:{.66 + n * .2:.2f}s">'
            + path(a, "#ff9df0", 17, extra='filter="url(#glow)"')
            + path(a, "#fff", 7) + '</g>'
        )

    parts += [
        path(d, "url(#skg)", 46, extra='class="halo" filter="url(#soft)"'),
        beam("url(#skg)", 22, extra='filter="url(#glow)"'),
        beam("url(#skg)", 12),
        beam("#fffbe8", 4.5),
        beam("#fff", 9, "shine", 'filter="url(#glow)"'),
        flare(x1, y1, 46, "charge"),
        f'<g class="head"><circle cx="{x1}" cy="{y1}" r="42" fill="url(#skf)"/></g>',
        flare(x2, y2, 80, "flash"),
        f'<circle class="fill ring" cx="{x2}" cy="{y2}" r="105" fill="none" stroke="#ffe27a" stroke-width="5"/>',
    ]

    for dx, dy, color in [
        (-95, 10, "#ffe27a"), (-70, 62, "#ff7ad9"), (-12, 92, "#ffe27a"), (48, 68, "#8ff0ff"),
        (-82, -48, "#8ff0ff"), (-28, -74, "#ffe27a"), (80, 24, "#ff7ad9"),
    ]:
        ray = f"M{x2 + dx * .2} {y2 + dy * .2}L{x2 + dx} {y2 + dy}"
        parts.append(path(ray, color, 5, extra='class="spark" pathLength="100"'))

    parts.append("</g>")
    return parts


def build_svg():
    o = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1672 941" width="1672" height="941" '
        'font-family="Inter, \'Segoe UI\', Helvetica, Arial, sans-serif">',
        '''<defs>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%">
  <feGaussianBlur stdDeviation="7" result="b"/>
  <feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
</filter>
<filter id="soft" x="-50%" y="-100%" width="200%" height="300%">
  <feGaussianBlur stdDeviation="18"/>
</filter>
<linearGradient id="title" gradientUnits="userSpaceOnUse" x1="150" x2="785">
  <stop offset=".3"  stop-color="#fff"/>
  <stop offset=".68" stop-color="#d9c8fb"/>
  <stop offset=".69" stop-color="#a355f7"/>
  <stop offset="1"   stop-color="#8b2fe8"/>
</linearGradient>
<linearGradient id="sub" gradientUnits="userSpaceOnUse" x1="150" x2="632">
  <stop stop-color="#a98cf0"/>
  <stop offset=".5"  stop-color="#d5c6f8"/>
  <stop offset="1"   stop-color="#a584ee"/>
</linearGradient>
<linearGradient id="edge" gradientUnits="userSpaceOnUse" x1="920" y1="300" x2="1470" y2="600">
  <stop stop-color="#8f8cff"/>
  <stop offset=".55" stop-color="#4c7dff"/>
  <stop offset="1"   stop-color="#e45cff"/>
</linearGradient>
<linearGradient id="btn" x2="1" y2="1">
  <stop stop-color="#7a25dc"/>
  <stop offset="1" stop-color="#5b1fc4"/>
</linearGradient>
<linearGradient id="icon" x1="0" y1="0" x2="0" y2="1">
  <stop stop-color="#e3b8ff"/>
  <stop offset="1" stop-color="#8b4dea"/>
</linearGradient>
<linearGradient id="g" x2="1" y2="1">
  <stop stop-color="#4f22d0"/>
  <stop offset="1" stop-color="#a632e8"/>
</linearGradient>
</defs>''',
        rect(0, 0, 1672, 941, 0, "#050515"),
    ]

    for d, c, w, a in [
        ("M1690 90C1560 230 1620 330 1450 420S1330 570 1420 640", "#7a1fc0", 60, .55),
        ("M1690 250C1540 330 1540 470 1340 560",                  "#1d3fd0", 45, .5),
        ("M-20 560C130 600 120 690 360 700",                      "#3a1b9a", 36, .6),
        ("M1150 960C1350 860 1500 930 1690 820",                  "#4a1aa8", 45, .55),
    ]:
        o.append(path(d, c, w, extra=f'opacity="{a}" filter="url(#soft)"'))
        o.append(path(d, c, 1.5, extra='opacity=".8"'))

    for i in range(9):
        o.append(path(f"M{960+i*65} 630L{760+i*115} 735", "#3b32a0", 1, extra='opacity=".3"'))
    for y in (650, 675, 705):
        o.append(path(f"M880 {y}H1600", "#3b32a0", 1, extra='opacity=".25"'))
    for x, c in [(930, "#4b35d0"), (1120, "#1f8cff"), (1380, "#a530e0")]:
        o.append(f'<ellipse cx="{x}" cy="648" rx="70" ry="16" fill="{c}" opacity=".6" filter="url(#soft)"/>')

    o.append(path("M97 90H1596", "#2a2448", 1))
    o.append(f'<g transform="translate(31 6)">{"".join(logo_parts())}</g>')
    o.extend(nav_parts("home"))

    o.append(rect(150, 159, 248, 51, 25, "#1c1040", "#43247e"))
    o.append(T2(175, 193, "AI Powered Game", 23, 200, "#b57cff", 500))
    o.append(T2(148, 322, "Tic-Tac-Toe", 111, 637, "url(#title)", 800))
    o.append(T2(150, 408, "AI vs Human", 70, 482, "url(#sub)", 700))
    o.append(T2(149, 470, "Play the classic game with intelligent AI opponents", 26, 645, "#c9c6dc"))
    o.append(T2(149, 505, "using Minimax and Alpha-Beta Pruning algorithms.", 26, 620, "#c9c6dc"))

    o.append(rect(149, 553, 304, 75, 20, "url(#btn)", "#a34cf5", 2))
    o.append(path("M219 578L241 590L219 603Z", "#fff", 3, "#fff"))
    o.append(T2(263, 599, "Play Game", 25, 130, weight=700))
    o.append(rect(485, 554, 311, 73, 20, "#07081c", "#8fb0ee", 2))
    o.append(path("M564 581Q556 575 548 579V601Q556 598 564 603Q572 598 580 601V579Q572 575 564 581V603", "#fff", 2.5))
    o.append(T2(597, 598, "How It Works", 24, 147, weight=500))

    board_path = (
        "M1048 188L1447 170Q1476 169 1470 198L1398 590Q1392 618 1362 616"
        "L942 590Q912 587 921 559L1020 212Q1027 190 1048 188Z"
    )
    o.append(path(board_path, "url(#edge)", 5, "#151040", 'transform="translate(12 11)" filter="url(#glow)"'))
    o.append(path(board_path, "url(#edge)", 6, "#0d0c2a", 'filter="url(#glow)"'))
    o.append(path(board_path, "#e9ddff", 1.5))
    o.append(path("M1047 201L1451 187L1382 595L940 576Z", "#453b7c", 3))
    o.append(path("M1167 197L1075 582M1310 192L1228 589M1013 319L1429 318M977 442L1406 451", "#453b7c", 4))

    for a in [
        "M1056 224L1116 290M1130 222L1044 292",
        "M1336 215L1398 282M1412 212L1320 286",
        "M1162 345L1220 416M1237 345L1143 414",
        "M994 472L1048 546M1075 470L973 546",
    ]:
        o.append(neon(f'<path d="{a}" fill="none" stroke-width="{{w}}" stroke-linecap="round"/>', "#9d45ff", "#dcb5ff"))
    for x, y, rx, ry in [(1220, 253, 36, 31), (1055, 380, 35, 33), (1313, 517, 39, 35)]:
        o.append(neon(
            f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate(-18 {x} {y})" fill="none" stroke-width="{{w}}"/>',
            "#19bfff", "#9df3ff",
        ))

    o.extend(strike_parts())

    for x, w in [(140, 452), (623, 436), (1091, 451)]:
        o.append(rect(x, 726, w, 154, 22, "#100d2c", "#3d2b72"))
    for x in (168, 646, 1120):
        o.append(rect(x, 751, 92, 88, 18, "#1f1548", "#35246c"))

    brain = (
        "M213 779C206 769 193 775 195 784C184 787 183 801 192 805C190 815 204 821 213 812Z"
        "M215 779C222 769 235 775 233 784C244 787 245 801 236 805C238 815 224 821 215 812Z"
        "M196 784Q204 784 204 791M192 805Q197 798 204 801M232 784Q224 784 224 791M236 805Q231 798 224 801"
    )
    o.append(path(brain, "#c48cff", 3.5))
    o.append(path("M698 772L675 800H690L684 821L708 791H693Z", "#c48cff", 4))
    for x, y, h in [(1144, 798, 17), (1160, 786, 29), (1176, 772, 43)]:
        o.append(rect(x, y, 11, h, 2, "url(#icon)"))

    for x, title, tw, l1, w1, l2, w2 in [
        (290,  "Minimax",              98,  "Optimal decision-making",    224, "for unbeatable play",           172),
        (762,  "Alpha-Beta Pruning",   224, "Faster and more efficient",  222, "search with the same accuracy", 274),
        (1242, "Performance Analysis", 252, "Compare moves, nodes and",   245, "execution time",                131),
    ]:
        o.append(T2(x, 775, title, 24, tw, weight=700))
        o.append(T2(x, 815, l1,    19, w1, "#b4b0cc"))
        o.append(T2(x, 843, l2,    19, w2, "#b4b0cc"))

    o.append("</svg>")
    return "".join(o)


LINKS = [
    ("home",      780, 16, 120, 48),
    ("game",      912, 16, 181, 48),
    ("analysis", 1124, 16, 160, 48),
    ("about",    1314, 16, 125, 48),
    ("settings", 1451, 16, 160, 48),
    ("game",      149, 553, 304, 75),
    ("how",       485, 554, 311, 73),
]


def crop(svg, x, y, w, h):
    part = svg.replace('viewBox="0 0 1672 941" width="1672" height="941"',
                       f'viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"', 1)
    data = base64.b64encode(part.encode()).decode()
    links = "".join(
        f'<a href="?page={p}" target="_self" aria-label="{p}" style="position:absolute;'
        f'left:{(lx-x)/w*100}%;top:{(ly-y)/h*100}%;width:{lw/w*100}%;height:{lh/h*100}%"></a>'
        for p, lx, ly, lw, lh in LINKS
        if x <= lx < x + w and y <= ly < y + h
    )
    return (
        f'<div style="position:relative"><img src="data:image/svg+xml;base64,{data}" '
        f'style="width:100%;display:block" alt="Tic-Tac-Toe AI">{links}</div>'
    )


def render_landing():
    svg  = build_svg()
    head = svg[:svg.index('<rect x="0" y="0"')]
    cut  = svg.index('<path d="M97 90H1596"')

    bg = svg[:cut].replace("<svg ", '<svg preserveAspectRatio="none" ', 1) + "</svg>"
    bg = base64.b64encode(bg.encode()).decode()
    fg = head + svg[cut:]

    def piece(box, width):
        return f'<div style="width:{width}">{crop(fg, *box)}</div>'

    def size(w):
        return f"calc({w} * var(--u))"

    nav   = piece((85, 8, 340, 76), size(430)) + piece((775, 8, 850, 76), size(1075))
    hero  = piece((135, 145, 680, 505), size(680)) + piece((895, 145, 620, 520), size(620))
    cards = "".join(piece(box, "24%") for box in
                    [(140, 726, 452, 154), (623, 726, 436, 154), (1091, 726, 451, 154)])
    mobile = "".join(crop(svg, *box) for box in [
        (85, 8, 340, 76), (775, 8, 850, 76), (135, 145, 680, 505), (895, 145, 620, 520),
        (140, 726, 452, 154), (623, 726, 436, 154), (1091, 726, 451, 154)])

    st.markdown(
        '<style>.stApp{background:#050515}header,footer,[data-testid="stHeader"],'
        '[data-testid="stSidebar"]{display:none!important}'
        '.block-container,[data-testid="stMainBlockContainer"]{padding:0!important;max-width:100%!important}'
        'body,html{overflow-x:hidden}'
        '.desktop{--u:min(calc(100vw / 1672), calc(100vh / 941));position:fixed;inset:0;'
        'display:flex;flex-direction:column;justify-content:space-between;padding:1vh 3vw 3vh;'
        'box-sizing:border-box;overflow:auto}'
        '.bg{position:absolute;left:0;top:0;width:100%;height:100%}'
        '.row{position:relative;display:flex;justify-content:space-between;align-items:center}'
        '.desktop .row:nth-of-type(3){justify-content:center;gap:2vw}'
        '@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-18px)}}'
        '.desktop .row:nth-of-type(2)>div:last-child,.mobile>div:nth-child(4)'
        '{animation:float 4s ease-in-out infinite}'
        '@media(prefers-reduced-motion:reduce){.desktop .row>div,.mobile>div{animation:none!important}}'
        '.mobile{display:none}'
        '@media(max-width:1100px){.desktop{--u:min(calc(100vw / 1400), calc(100vh / 941))}}'
        '@media(max-width:850px){.desktop{--u:min(calc(100vw / 1100), calc(100vh / 941))}'
        '.desktop .row:nth-of-type(3)>div{flex:1 1 30%;min-width:0}}'
        f'@media {MOBILE}{{.desktop{{display:none}}'
        '.mobile{display:flex;flex-direction:column;gap:12px;padding:8px;max-width:600px;margin:auto}'
        '.mobile{padding-top:calc(.09*min(100vw,600px) + 10px)}'
        '.mobile>div:nth-child(2){position:fixed!important;top:0;left:0;right:0;z-index:10;background:#0c0828}'
        '.mobile>div:nth-child(2)>div{max-width:600px;margin:auto}}'
        '@media(max-width:480px){.mobile{padding:5px;gap:8px}}'
        '</style>'
        f'<div class="desktop" style="background:url(data:image/svg+xml;base64,{bg}) center/cover no-repeat">'
        f'<div class="row">{nav}</div><div class="row">{hero}</div><div class="row">{cards}</div></div>'
        f'<div class="mobile">{mobile}</div>',
        unsafe_allow_html=True,
    )


def home_buttons():
    def go(p):
        st.query_params["page"] = p

    s = 1075 / 850
    items = [(f"h_{p}", p,
              f"calc(97vw - {(1625 - x) * s}*var(--u))", f"calc(1vh + {8 * s}*var(--u))",
              w * s, h * s)
             for p, x, y, w, h in LINKS[:5]]
    items += [(f"h_btn_{p}", p,
               f"calc(3vw + {x - 135}*var(--u))", f"calc(49vh - 3.985vw + {y - 349.5}*var(--u))",
               w, h)
              for p, x, y, w, h in LINKS[5:]]

    css = ":root{--u:min(calc(100vw / 1672),calc(100vh / 941))}"
    for key, _, left, top, w, h in items:
        css += (f".st-key-{key}{{position:fixed!important;z-index:5;left:{left}!important;top:{top}!important;"
                f"width:calc({w}*var(--u))!important;height:calc({h}*var(--u))!important}}"
                f".st-key-{key} div,.st-key-{key} button{{width:100%!important;height:100%!important;"
                "min-height:0!important;margin:0!important;padding:0!important}"
                f".st-key-{key} button{{background:transparent!important;border:0!important;"
                "border-radius:14px!important;color:transparent!important}"
                f".st-key-{key} button:hover{{background:rgba(255,255,255,.12)!important}}")
    css += f"@media {MOBILE}{{[class*='st-key-h_']{{display:none!important}}}}"
    css += "@media(max-width:1100px){[class*='st-key-h_']:not(.st-key-h_btn){--u:min(calc(100vw / 1400),calc(100vh / 941))}}"
    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

    for key, p, *_ in items:
        st.button(key, key=key, on_click=go, args=(p,))


def show_home():
    render_landing()
    home_buttons()


PURPLE, LILAC = "#a94cf5", "#b98cff"

A_ICONS = {
    "bars":   "M4 30V21H10V30ZM14 30V13H20V30ZM24 30V4H30V30Z",
    "pad":    "M9 8H25C31 8 34 26 29 27C25 28 24 21 20 21H14C10 21 9 28 5 27C0 26 3 8 9 8ZM8 15H14M11 12V18M23 13h1M26 17h1",
    "layers": "M17 4L31 11L17 18L3 11ZM3 18L17 25L31 18M3 24L17 31L31 24",
    "path":   "M7 27a3 3 0 1 0 .1 0M17 13a3 3 0 1 0 .1 0M28 3a3 3 0 1 0 .1 0M9 25L15 18M20 14L26 8",
    "target": "M29 12A14 14 0 1 1 22 5M23 14A7 7 0 1 1 18 10M17 17L30 4M26 2V8H32",
    "clock":  "M17 3a14 14 0 1 0 .1 0M17 9V17L23 21",
    "bolt":   "M19 3L7 19H16L14 31L27 14H18Z",
    "list":   "M12 7H31M12 17H31M12 27H31M3 7h1M3 17h1M3 27h1",
    "redo":   "M29 14C26 3 9 3 5 15M29 5V14H20M5 20C8 31 25 31 29 19M5 29V20H14",
    "cup":    "M9 3H25V13C25 25 9 25 9 13ZM9 7H3C3 15 6 17 10 17M25 7H31C31 15 28 17 24 17M17 23V29M10 31H24",
    "grid":   ("M12 2V32M22 2V32M2 12H32M2 22H32M4 4L9 9M9 4L4 9M25 4L30 9M30 4L25 9"
               "M25 25L30 30M30 25L25 30M17 4a3 3 0 1 0 .1 0M7 24a3 3 0 1 0 .1 0"),
}


def _img(svg, style):
    data = base64.b64encode(svg.encode()).decode()
    return f'<img src="data:image/svg+xml;base64,{data}" style="{style}">'


def icon(name, size=1.8, color=PURPLE):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 38 38">'
           f'<path d="{A_ICONS[name]}" fill="none" stroke="{color}" stroke-width="2.5" '
           'stroke-linecap="round" stroke-linejoin="round"/></svg>')
    return _img(svg, f"width:{size}em;height:{size}em;flex:none")


def grid_logo(width=120):
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="68 13 56 53">'
           + "".join(logo_mark()) + '</svg>')
    return _img(svg, f"width:{width}px;max-width:100%")


def _cell(i):
    return f"Row {i // 3 + 1}, Col {i % 3 + 1}"


def _table(cls, head, rows):
    out  = "".join(f'<div class="th">{h}</div>' for h in head)
    out += "".join(f"<div>{v}</div>" for row in rows for v in row)
    return f'<div class="grid {cls}">{out}</div>'


def _chart(title, pic, pairs, unit):
    top = max((max(p) for p in pairs), default=0) or 1
    s   = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 170" '
           'font-family="Segoe UI,Arial" font-size="12" fill="#fff">']
    for k in range(5):
        y     = 145 - k * 33
        tick  = top * k / 4
        label = f"{tick:,.0f}" if top >= 8 else f"{tick:.2f}"
        s.append(f'<path d="M62 {y}H515" stroke="#3a2c6e"/>'
                 f'<text x="56" y="{y + 4}" text-anchor="end">{label}{unit}</text>')
    slot  = 453 / max(len(pairs), 1)
    width = min(28, slot * .3)
    for n, pair in enumerate(pairs):
        mid = 62 + slot * (n + .5)
        for k, (v, color) in enumerate(zip(pair, (PURPLE, LILAC))):
            h = max(v / top * 132, 1.5)
            s.append(f'<rect x="{mid - width - 2 + k * (width + 4)}" y="{145 - h}" '
                     f'width="{width}" height="{h}" rx="2" fill="{color}"/>')
        s.append(f'<text x="{mid}" y="164" text-anchor="middle">Move {n + 1}</text>')
    s.append("</svg>")
    legend = (f'<span class="key"><i style="background:{PURPLE}"></i>Minimax'
              f'<i style="background:{LILAC}"></i>Alpha-Beta</span>')
    return (f'<div class="panel"><div class="title">{icon(pic)}{title}{legend}</div>'
            f'{_img("".join(s), "width:100%;display:block")}</div>')


def analysis_page(history, board, algo, optimal_moves):
    turns  = [{r["Algorithm"]: r for r in m["stats"]} for m in history if m["stats"]]
    result = check_winner(board)
    status = {HUMAN: "You Win", AI: "AI Wins", "Draw": "Draw"}.get(result, "In progress")
    nodes  = sum(t[algo]["Nodes"] for t in turns)
    avg    = sum(t[algo]["Time (ms)"] for t in turns) / max(len(turns), 1)

    head = (f'<div class="head"><div class="badge">{icon("bars", 2.6)}</div><div>'
            '<div class="h1">Game Analysis</div>'
            '<div>Analyze game performance, move decisions, and algorithm efficiency.</div></div></div>')

    overview = f'<div class="panel"><div class="title">{icon("layers")}Algorithm Overview</div>'
    for name, pic, text in [
        ("Minimax",    "layers", "Explores all possible moves to find the optimal decision.<br>Complexity: O(b^d)."),
        ("Alpha-Beta", "bolt",   "Prunes unnecessary branches, reducing the number of nodes (improves efficiency)."),
    ]:
        used      = " used" if turns and name == algo else ""
        overview += f'<div class="algo{used}">{icon(pic)}<b>{name}</b><span>{text}</span></div>'
    overview += "</div>"

    values  = ([f'<span class="pill">{algo}</span>', len(history), f"{nodes:,}", f"{avg:.2f} ms",
                f'<span class="pill {"win" if result else ""}">{status}</span>']
               if turns else ["—"] * 5)
    summary = f'<div class="panel summary"><div class="title">{icon("bars")}Analysis Summary</div>'
    for k, v in zip(["Algorithm", "Moves Analyzed", "Nodes Explored", "Avg. Execution Time", "Game Result"], values):
        summary += f'<div class="line"><span>{k}</span><b>{v}</b></div>'
    summary += "</div>"

    if not turns:
        left = (f'<div class="panel empty">{grid_logo()}'
                '<div class="h1">No Game Analysis Yet</div>'
                '<div>There is no game data to analyze.<br>Play a game to view move-by-move analysis, '
                'performance<br>metrics, and algorithm comparison.</div>'
                '<a class="play" href="?page=game" target="_self">&#9654;&nbsp; Play Game Now</a></div>')
        return AN_CSS + (f'<div class="an">{head}<div class="layout none"><div>{left}</div>'
                         f'<div class="side">{overview}{summary}</div></div></div>')

    good  = optimal_moves(history)
    cards = "".join(
        f'<div class="panel card">{icon(pic, 2)}<div><span>{label}</span><b>{v}</b></div></div>'
        for pic, label, v in [
            ("pad",    "Total Moves",        len(history)),
            ("layers", "Nodes Explored",     f"{nodes:,}"),
            ("path",   "Optimal Moves",      f"{good} of {len(history)}"),
            ("target", "Decision Accuracy",  f"{good / len(history) * 100:.1f}%"),
            ("clock",  "Avg. Execution Time",f"{avg:.2f} ms"),
        ]
    )

    rows = []
    for n, t in enumerate(turns, 1):
        a, b  = t["Minimax"], t["Alpha-Beta"]
        score = t[algo]["Score"]
        meaning = ("AI can force a win" if score > 0 else
                   "You can force a win" if score < 0 else "Draw with best play")
        rows.append([n, _cell(a["Move"]), _cell(b["Move"]),
                     "Yes" if a["Move"] == b["Move"] else "No",
                     f'{a["Score"]} / {b["Score"]}', meaning,
                     f'{a["Nodes"]:,}', f'{b["Nodes"]:,}',
                     f'{a["Time (ms)"]:.2f} ms', f'{b["Time (ms)"]:.2f} ms'])

    decisions = (f'<div class="panel"><div class="title">{icon("list")}AI Decisions (Move-by-Move)</div>'
                 + _table("ten", ["#", "Minimax Move", "Alpha-Beta Move", "Same?", "Score (Min / AB)",
                                  "Decision", "Min Nodes", "AB Nodes", "Min Time", "AB Time"], rows)
                 + "</div>")

    charts = ('<div class="two">'
              + _chart("Nodes Explored Comparison", "target",
                       [(t["Minimax"]["Nodes"], t["Alpha-Beta"]["Nodes"]) for t in turns], "")
              + _chart("Execution Time Comparison", "clock",
                       [(t["Minimax"]["Time (ms)"], t["Alpha-Beta"]["Time (ms)"]) for t in turns], " ms")
              + "</div>")

    moves = (f'<div class="panel"><div class="title">{icon("redo")}Move History</div>'
             + _table("four", ["Turn", "Player", "Mark", "Cell"],
                      [[n, m["player"], AI if m["player"] == "AI" else HUMAN, _cell(m["cell"])]
                       for n, m in enumerate(history, 1)])
             + "</div>")

    banner_title = f"Result: {status}" if result else "Game in progress"
    text = {AI:     f"The AI won the game using the {algo} algorithm.",
            HUMAN:  f"You beat the AI, which was using the {algo} algorithm.",
            "Draw": f"Neither side could win against the {algo} AI.",
            }.get(result, "Finish the game to see the final result.")
    banner = (f'<div class="panel banner">{icon("cup", 3, "#4ade80")}<div>'
              f'<div class="title">{banner_title}</div>{text}</div></div>')

    return AN_CSS + (f'<div class="an">{head}<div class="layout full">'
                     f'<div><div class="cards">{cards}</div>{decisions}{charts}</div>'
                     f'<div class="side">{overview}{summary}{banner}</div></div>'
                     f'{moves}</div>')


AN_CSS = "<style>" + "".join([
    ".an{position:fixed;left:0;right:0;bottom:0;top:calc(86*var(--u));overflow:auto;z-index:4;"
    "box-sizing:border-box;padding:.7em 1.5em 1.5em;color:#fff;font-size:max(11px,calc(16*var(--u)));line-height:1.4}",
    ".an .head{display:flex;gap:1.1em;align-items:center;margin-bottom:.8em;flex-wrap:wrap}",
    ".an .badge{display:flex;padding:.7em;border-radius:.8em;background:#24135a;border:1px solid #4b2a8c}",
    ".an .h1{font-size:clamp(1.2em,3vw,2.1em);font-weight:800;line-height:1.2}",
    ".an .layout{display:grid;grid-template-columns:minmax(0,1fr) 25em;gap:1.4em;align-items:start}",
    ".an .panel{background:rgba(19,11,52,.92);border:1px solid #4b2a8c;border-radius:.8em;padding:.8em 1em;margin-bottom:1em}",
    ".an .title{display:flex;align-items:center;gap:.7em;font-size:1.15em;font-weight:700;margin-bottom:.5em;flex-wrap:wrap}",
    ".an .cards{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1em}",
    ".an .card{display:flex;gap:.8em;justify-content:center;text-align:center}",
    ".an .card span{display:block;font-size:.9em}.an .card b{display:block;font-size:1.8em;white-space:nowrap}",
    ".an .grid{display:grid;text-align:center;font-size:.85em;overflow-x:auto;-webkit-overflow-scrolling:touch}",
    ".an .ten{grid-template-columns:2.5em repeat(2,1.2fr) .7fr 1.2fr 1.7fr repeat(4,1fr)}",
    ".an .four{grid-template-columns:repeat(4,1fr)}",
    ".an .grid>div{padding:.4em .3em;border-bottom:1px solid #30235f}",
    ".an .grid>.th{background:#3b1c80;font-weight:700}",
    ".an .two{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1em}",
    ".an .two .title{flex-wrap:wrap;font-size:1em}",
    ".an .key{margin-left:auto;font-size:.7em;font-weight:400;display:flex;align-items:center;gap:.5em;flex-wrap:wrap}",
    ".an .key i{width:1em;height:1em;border-radius:2px;margin-left:.6em}",
    ".an .algo{display:grid;grid-template-columns:2.2em 6em 1fr;gap:.6em;align-items:center;"
    "padding:.8em .4em;border-top:1px solid #30235f}",
    ".an .algo span{font-size:.85em}.an .used{background:#2b1568;border-radius:.6em}",
    ".an .line{display:flex;justify-content:space-between;align-items:center;padding:.6em .4em;border-top:1px solid #30235f;flex-wrap:wrap;gap:.3em}",
    ".an .pill{background:#5b23b8;border-radius:2em;padding:.2em 1em}.an .pill.win{background:#1d7a45}",
    ".an .banner{display:flex;gap:1em;align-items:center;border-color:#4ade80;background:#0f3b32;flex-wrap:wrap}",
    ".an .banner .title{margin:0}",
    ".an .none{align-items:stretch}.an .none>div{display:flex;flex-direction:column}",
    ".an .none .panel{margin-bottom:0}.an .none .side{gap:1em}.an .none .side>.panel:last-child{flex:1}",
    ".an .empty{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1em;text-align:center}",
    ".an .play{background:linear-gradient(135deg,#4f22d0,#a632e8);color:#fff!important;text-decoration:none!important;"
    "font-weight:700;padding:.8em 2.5em;border-radius:.8em}",
    ".an:has(.none){display:flex;flex-direction:column}",
    ".an .layout.none{flex:1 0 auto}",
    ".an .none .summary{display:flex;flex-direction:column}",
    ".an .none .summary .line{flex:1}",
    ".an .empty{font-size:clamp(1em,2vw,1.6em)}",
    ".an .empty img{width:min(12em,40vw)!important}",
    "@media(max-width:1100px){.an .cards{grid-template-columns:repeat(3,minmax(0,1fr))}}",
    "@media(max-width:900px){.an .layout,.an .two{grid-template-columns:1fr}"
    ".an .cards{grid-template-columns:repeat(2,1fr)}"
    ".an .algo{grid-template-columns:2.2em 1fr}}",
    "@media(max-width:600px){.an{padding:.5em .8em 1em;font-size:12px}"
    ".an .cards{grid-template-columns:repeat(2,1fr)}"
    ".an .h1{font-size:1.4em}"
    ".an .ten{min-width:600px}}",
    "@media(max-width:400px){.an .cards{grid-template-columns:1fr}}",
    ".an .full{align-items:stretch;margin-bottom:1em}",
    ".an .full>div{display:flex;flex-direction:column}",
    ".an .full>div>:last-child,.an .full .two>.panel{margin-bottom:0}",
    ".an .full .two,.an .full .side>.banner{flex:1}",
    "@media(max-width:1100px){.an .layout,.an .two{grid-template-columns:minmax(0,1fr)}"
    ".an .layout>div,.an .panel{min-width:0}"
    ".an .algo{grid-template-columns:2.2em minmax(0,1fr)}.an .algo span{grid-column:2}"
    ".an .ten{min-width:0;grid-template-columns:2.5em repeat(9,minmax(6.5em,1fr))}}",
]) + "</style>"


def settings_art(algo, starter):
    soft, edge = "#d6d0ea", "#5b32a0"

    def option(x, y, w, h, on):
        cy = y + (40 if y < 500 else 48)
        cx = 363 if x < 600 else 921
        dot = (f'<circle cx="{cx}" cy="{cy}" r="18" fill="#8b2bf0" stroke="#b876ff" stroke-width="2"/>'
               f'<circle cx="{cx}" cy="{cy}" r="6" fill="#fff"/>') if on else O(cx, cy, 17, "#7d749f", 2.5)
        return R(x, y, w, h, 12, "#33136e" if on else "#110932",
                 "#b14cff" if on else "#3d2b72", 2.5 if on else 1.5) + dot

    a = [
        '<g transform="translate(-56 0)">',
        '<circle cx="836" cy="136" r="38" fill="#24105a" stroke="#6a32c0" stroke-width="2"/>',
        I("gear", 814, 113, s=1.3),
        T(836, 225, "Game Settings", 46, 317, weight=800, mid=True),
        T(836, 265, "Customize the game behavior and AI configuration.", 22, 487, soft, 400, True),
        R(271, 309, 1132, 450, 26, "#0c0628", "#6a32c0", 2),
    ]
    for x in (298, 859):
        a += [R(x, 334, 518, 390, 16, "#150a3a", "#43247e"),
              R(x + 26, 349, 76, 73, 14, "#24105a", "#5b32a0")]
    a += [
        I("layers", 338, 361, "#c9a4ff", 1.4),
        P("M916 371a8 8 0 1 0 .1 0M902 399C902 381 931 381 931 399Z"
          "M933 373a7 7 0 0 1 0 13M937 388Q946 390 946 399", "#c9a4ff", 3),
        T(420, 379, "Algorithm", 26, 124, weight=700),
        T(420, 413, "Choose the AI algorithm for decision making.", 19, 366, soft, 400),
        T(983, 379, "Who Starts", 26, 141, weight=700),
        T(983, 413, "Select which player makes the first move.", 19, 338, soft, 400),
        option(319, 450, 475, 116, algo == "Minimax"),
        option(318, 584, 477, 118, algo == "Alpha-Beta"),
        option(881, 453, 475, 113, starter == "Human"),
        option(881, 584, 475, 117, starter == "AI"),
        I("user", 964, 479, "#c9a4ff", 1.5),
        I("bot", 967, 610, "#c9a4ff", 1.55),
    ]
    for x, y, title, tw, lines in [
        (420,  488, "Minimax",     89, [("Explores all possible moves", 224), ("to find the optimal decision.", 230)]),
        (420,  622, "Alpha-Beta", 125, [("A faster version of Minimax", 230), ("that prunes unnecessary moves.", 269)]),
        (1041, 500, "Human",       79, [("You will make the first move.", 238)]),
        (1041, 634, "AI",          22, [("The AI will make the first move.", 258)]),
    ]:
        a.append(T(x, y, title, 23, tw, weight=700))
        for n, (line, w) in enumerate(lines):
            a.append(T(x, y + 31 + n * 27, line, 19, w, soft, 400))
    a += [
        R(543, 793, 273, 64, 32, "#0c0628", edge, 2),
        I("redo", 587, 812, s=.75),
        T(625, 832, "Reset to Default", 20, 147, weight=700),
        R(847, 793, 283, 64, 32, "#6a06dc", "#a43cff", 2),
        P("M906 825L914 833L929 817", "#fff", 3.5),
        T(943, 832, "Save Settings", 20, 128, weight=700),
        "</g>",
    ]
    return a


def wave_bg():
    paths = "".join(
        P(d, "#8a14e0", 46, 'opacity=".18"') + P(d, "#a62cff", 14, 'opacity=".25"')
        + P(d, "#c56bff", 2, 'opacity=".7"')
        for d in ("M-20 450C130 420 140 270 370 150", "M1360 960C1470 830 1520 720 1700 695")
    )
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1672 941" '
           f'preserveAspectRatio="none">{paths}</svg>')
    return _img(svg, "position:fixed;left:0;top:0;width:100vw;height:100vh")


ABOUT_ICONS = {
    "brain": "M16 5C11 0 4 4 7 9C1 10 1 19 7 20C4 27 11 33 16 28ZM18 5C23 0 30 4 27 9C33 10 33 19 27 20C30 27 23 33 18 28Z"
             "M7 9Q11 9 11 13M7 20Q10 16 13 19M27 9Q23 9 23 13M27 20Q24 16 21 19",
    "bolt":  "M20 1L6 20H15L12 33L28 13H19Z",
    "code":  "M10 8L1 17L10 26M24 8L33 17L24 26M21 4L13 30",
}
ABOUT_ICONS.update({k: ICONS[k] for k in ("info", "layers", "user", "bars", "pad")})


def about_page():
    def ic(name, size=1.7):
        svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="-2 -2 38 38">'
               f'<path d="{ABOUT_ICONS[name]}" fill="none" stroke="#c58bff" stroke-width="2.5" '
               'stroke-linecap="round" stroke-linejoin="round"/></svg>')
        return _img(svg, f"width:{size}em;height:{size}em;flex:none")

    cells = [R(x, y, 82, 82, 10, "#120a3a", "#8a45d8", 2)
             for y in (2, 89, 176) for x in (2, 89, 176)]
    cells += [X(x, x, 17, "#c58bff", 7) for x in (43, 130, 217)]
    cells += [O(130, 43, 17.5, "#c58bff", 7), O(43, 217, 17.5, "#c58bff", 7)]
    board = _img('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 260">'
                 + "".join(cells) + "</svg>", "flex:1;min-height:0;width:100%")

    rows = "".join(f'<div class="row"><i>{ic(n, 1.5)}</i><span>{t}</span></div>' for n, t in [
        ("user", "Human vs AI gameplay"),
        ("layers", "Two search algorithms"),
        ("bars", "Move-by-move performance comparison")])

    feats = "".join(
        f'<div class="box"><div class="t">{ic(n)}{t}</div><div class="d">{d}</div></div>'
        for n, t, d in [
            ("brain", "Minimax", "Explores possible game outcomes to select the best move."),
            ("bolt", "Alpha-Beta Pruning", "Skips branches that cannot affect the final decision, reducing search work."),
            ("bars", "Performance Analysis", "Compares selected moves, explored nodes and execution time.")])

    chips = "".join(f'<div class="chip">{ic(n, 1.3)}{t}</div>' for n, t in [
        ("code", "Python"), ("pad", "Streamlit"),
        ("layers", "Minimax"), ("bolt", "Alpha-Beta Pruning")])

    css = ("<style>"
        ".ab{position:fixed;left:0;right:0;bottom:0;top:calc(86*var(--u));z-index:4;box-sizing:border-box;"
        "padding:1em 2.5vw;display:flex;flex-direction:column;gap:1em;overflow:hidden;color:#fff;"
        "font-size:min(1.2vw,2.2vh);line-height:1.45}"
        ".ab .head{display:flex;align-items:center;gap:1em}"
        ".ab .h1{font-size:2.4em;font-weight:800;line-height:1.2}"
        ".ab .box{background:#0e0830;border:1px solid #6b32b4;border-radius:.8em;padding:.9em 1.4em;box-sizing:border-box}"
        ".ab .t{display:flex;align-items:center;gap:.7em;font-size:1.45em;font-weight:700}"
        ".ab .d{color:#dcd8ee;margin-top:.5em;font-size:1.05em}"
        ".ab .top{flex:1;min-height:0;display:grid;grid-template-columns:2fr 1fr;grid-template-rows:100%;gap:1em}"
        ".ab .top>.box{display:flex;flex-direction:column;min-height:0;gap:.5em}"
        ".ab .row{flex:1;display:flex;align-items:center;gap:1.2em;border-bottom:1px solid #37246e}"
        ".ab .row i{display:flex;padding:.3em 1em;background:#1c0e4a;border:1px solid #43247e;border-radius:.5em}"
        ".ab .three{display:grid;grid-template-columns:repeat(3,1fr);gap:1em}"
        ".ab .built{display:flex;align-items:center;justify-content:space-between;gap:1em}"
        ".ab .chip{display:flex;align-items:center;justify-content:center;gap:.6em;flex:0 1 16em;"
        "padding:.6em;background:#150a3e;border:1px solid #5b32a0;border-radius:1em;font-weight:600}"
        ".ab .foot{text-align:center;font-weight:600}"
        "@media(max-width:1100px){.ab{font-size:min(1.4vw,2.2vh)}}"
        "@media(max-width:700px){.ab{overflow:auto;font-size:clamp(12px,3.5vw,16px);padding:.7em 3vw}"
        ".ab .top,.ab .three{grid-template-columns:1fr;grid-template-rows:auto;flex:none}"
        ".ab .built{flex-wrap:wrap}.ab .h1{font-size:2em}}"
        "@media(max-width:400px){.ab .chip{flex:1 1 100%;max-width:100%}}"
        "</style>")

    return (css + '<div class="ab">'
        f'<div class="head">{ic("info", 4)}<div><div class="h1">About the Project</div>'
        '<div>A classic game used to explore intelligent decision-making.</div></div></div>'
        f'<div class="top"><div class="box"><div class="t">{ic("layers")}Project Overview</div>'
        '<div class="d">Tic-Tac-Toe AI is an interactive game where a human player competes against an '
        'AI opponent. It demonstrates how search algorithms evaluate possible moves and choose decisions.</div>'
        f'{rows}</div><div class="box"><div class="t">{ic("pad")}The Game</div>{board}</div></div>'
        f'<div class="three">{feats}</div>'
        f'<div class="box built"><div class="t">{ic("code")}Built With</div>{chips}</div>'
        '<div class="foot">AI &nbsp;&#8226;&nbsp; Search Algorithms &nbsp;&#8226;&nbsp; Game Strategy</div></div>')


def how_page():
    paths = {**ICONS, **ABOUT_ICONS}

    def svg(body, box, style):
        return _img(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{body}</svg>', style)

    def ic(name, size=1.7, color="#d29bff"):
        return svg(P(paths[name], color, 2.5), "-2 -2 38 38", f"width:{size}em;height:{size}em;flex:none")

    def neon(d, color, core, w):
        return (P(d, color, w * 1.9, 'opacity=".3"') + P(d, color, w) + P(d, core, w * .3))

    def board(x=False, o=False):
        s = (R(3, 3, 114, 114, 8, "#100a35", "#6b32b4", 2)
             + P("M41 3V117M79 3V117M3 41H117M3 79H117", "#6b32b4", 2))
        if x:
            s += neon("M50 50L70 70M70 50L50 70", "#c04cff", "#f3d9ff", 7)
        if o:
            s += neon("M98 12a10 10 0 1 1-.1 0", "#19bfff", "#d5f8ff", 6)
        return svg(s, "0 0 120 120", "flex:1;min-height:0;width:100%")

    hero = svg(
        '<path d="M45 130L245 92L400 125V137L200 180L45 142Z" fill="#12063d" stroke="#5b2fd0" stroke-width="2"/>'
        '<path d="M45 130L245 92L400 125L200 167Z" fill="#1d0c5c" stroke="#9b5cff" stroke-width="3"/>'
        + neon("M105 35L190 125M185 30L105 130", "#b43cff", "#f0ccff", 24)
        + neon("M280 22C315 22 335 48 335 76S312 128 278 128S225 105 225 75S248 22 280 22Z",
               "#1599ff", "#c9f4ff", 19),
        "0 0 420 185", "height:11em;max-width:45%;margin-right:3em")

    steps = '<b class="next">&raquo;</b>'.join(
        f'<div class="box step"><div class="t"><i class="num">{n}</i>{title}</div>'
        f'<div class="info"><i class="ico">{ic(pic, 2.6)}</i><span>{text}</span></div></div>'
        for n, (pic, title, text) in enumerate([
            ("gear", "Choose Settings", "Select the algorithm (Minimax or Alpha-Beta) and who makes the first move."),
            ("pad", "Play the Game", "Take turns with the AI on the Tic-Tac-Toe board."),
            ("brain", "AI Decision", "The AI analyzes possible moves using the selected algorithm and chooses the best move."),
            ("bars", "View Analysis", "See detailed results like nodes explored, execution time, and move history."),
        ], 1))

    algos = "".join(
        f'<div class="algo"><i class="ico">{ic(pic, 2.6)}</i><div class="grow"><b>{name}</b><br>{text}</div>'
        f'<span class="tag">{ic(tag_pic, 1.2)}{tag}</span></div>'
        for pic, name, text, tag_pic, tag in [
            ("brain", "Minimax", "Explores all possible moves, evaluates the outcomes, and selects the optimal move.",
             "target", "Accurate"),
            ("bolt", "Alpha-Beta Pruning", "An optimized version of Minimax that skips unnecessary branches, "
             "giving the same result faster.", "bolt", "Faster"),
        ])

    flow = '<b class="next">&#10140;</b>'.join(
        f'<div class="turn">{pic}<span class="label {cls}">{label}</span></div>'
        for pic, cls, label in [
            (board(), "start", "Start"),
            (board(x=True), "you", "Your Move<br>(X)"),
            (board(x=True, o=True), "ai", "AI Response<br>(O)"),
        ])

    css = ("<style>"
        ".hw{position:fixed;left:0;right:0;bottom:0;top:calc(86*var(--u));z-index:4;box-sizing:border-box;"
        "padding:1em 2.5vw;display:flex;flex-direction:column;gap:1.1em;overflow:hidden;color:#fff;"
        "font-size:min(1.2vw,2.2vh);line-height:1.45}"
        ".hw i{font-style:normal}"
        ".hw .hero{display:flex;justify-content:space-between;align-items:center}"
        ".hw .pill{display:inline-block;background:#4a1596;border:1px solid #7b35d8;border-radius:2em;padding:.1em 1.2em}"
        ".hw .h1{font-size:3.2em;font-weight:800;line-height:1.25}.hw .h1 em{font-style:normal;color:#b044ff}"
        ".hw .sub{font-size:1.15em;color:#dcd8ee}"
        ".hw .line{width:4em;height:.3em;border-radius:1em;background:#a23cff;margin-top:.7em}"
        ".hw .box{background:rgba(16,9,48,.92);border:1px solid #6b32b4;border-radius:.9em;padding:.8em 1.2em;box-sizing:border-box}"
        ".hw .steps{display:flex;align-items:stretch;gap:.8em}"
        ".hw .step{flex:1 1 0;display:flex;flex-direction:column}"
        ".hw .t{display:flex;align-items:center;gap:.8em;font-size:1.25em;font-weight:700}"
        ".hw .num{width:1.7em;height:1.7em;flex:none;border-radius:50%;display:flex;align-items:center;"
        "justify-content:center;background:linear-gradient(135deg,#a84bff,#6a1fd6)}"
        ".hw .info{flex:1;display:flex;align-items:center;gap:1em;margin-top:.6em;color:#dcd8ee}"
        ".hw .ico{display:flex;flex:none;padding:.6em;background:#24105a;border:1px solid #5b32a0;border-radius:.7em}"
        ".hw .next{align-self:center;color:#b044ff;font-size:2.2em}"
        ".hw .bottom{flex:1;min-height:0;display:grid;grid-template-columns:1fr 1.05fr;grid-template-rows:100%;gap:1.2em}"
        ".hw .bottom>.box{display:flex;flex-direction:column;gap:.7em;min-height:0}"
        ".hw .algo{flex:1;display:flex;align-items:center;gap:1em;padding:.4em 1em;background:#150a3e;"
        "border:1px solid #43247e;border-radius:.8em;color:#dcd8ee}"
        ".hw .algo b{color:#fff;font-size:1.15em}.hw .grow{flex:1}"
        ".hw .tag{display:flex;align-items:center;gap:.5em;background:#321a78;border-radius:.6em;padding:.4em .9em;color:#fff;font-weight:700}"
        ".hw .flow{flex:1;min-height:0;display:flex;align-items:stretch;gap:1em}"
        ".hw .turn{flex:1 1 0;min-height:0;display:flex;flex-direction:column;align-items:center;gap:.6em}"
        ".hw .label{width:75%;min-height:3em;display:flex;align-items:center;justify-content:center;"
        "text-align:center;line-height:1.3;font-weight:700;border-radius:.8em;border:1px solid}"
        ".hw .start{background:#29264a;border-color:#4f4a70}.hw .you{background:#2b1060;border-color:#b044ff}"
        ".hw .ai{background:#0c2250;border-color:#19bfff}"
        "@media(max-width:1100px){.hw{font-size:min(1.4vw,2.2vh)}}"
        "@media(max-width:800px){.hw{overflow:auto;font-size:clamp(12px,3.5vw,16px);padding:.8em 3vw}"
        ".hw .steps{flex-direction:column}.hw .step{flex:none}.hw .next{display:none}.hw .hero img{display:none}"
        ".hw .bottom{flex:none;grid-template-columns:1fr;grid-template-rows:auto}.hw .turn img{min-height:8em}}"
        "@media(max-width:480px){.hw .h1{font-size:2em}.hw .flow{flex-direction:column}}"
        "@media(max-width:1100px){.hw>*{flex-shrink:0}.hw .flow{flex:none}.hw .turn{min-width:0}"
        ".hw .turn img{flex:none!important;height:auto!important;min-height:0!important}}"
        "@media(max-width:480px){.hw .flow{align-items:center}.hw .turn{flex:none;width:100%}"
        ".hw .turn img{width:min(14em,70%)!important}}"
        "</style>")

    return (css + '<div class="hw">'
        '<div class="hero"><div><span class="pill">How It Works</span>'
        '<div class="h1">How Tic-Tac-Toe <em>AI</em> Works</div>'
        '<div class="sub">Understand the game flow, AI algorithms, and how decisions are made<br>behind each move.</div>'
        f'<div class="line"></div></div>{hero}</div>'
        f'<div class="steps">{steps}</div>'
        f'<div class="bottom"><div class="box"><div class="t">{ic("layers")}AI Algorithms</div>{algos}</div>'
        f'<div class="box"><div class="t">{ic("bars")}Game Flow Example</div>'
        f'<div class="flow">{flow}</div></div></div></div>')


def side_bar():
    def pic(parts, box, style):
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{box}">{"".join(parts)}</svg>'
        return _img(svg, style)

    def head(name, title, sub=""):
        sub = f"<small>{sub}</small>" if sub else ""
        return ('<div class="hd">' + pic([I(name, 0, 0, "#c9a4ff")], "-3 -3 40 40", "width:2em;height:2em")
                + f"<div><b>{title}</b>{sub}</div></div>")

    def tile(cx, cy, size, angle):
        h = size / 2
        return (f'<g transform="rotate({angle} {cx} {cy})">'
                + R(cx - h + 6, cy - h + 9, size, size, 16, "#1d0b4d")
                + R(cx - h, cy - h, size, size, 16, "#3b1a86", "#6a3fc8", 2) + "</g>")

    tiles = pic([tile(62, 82, 92, -16), X(62, 82, 22, "#c56bff", 13),
                 tile(166, 64, 82, -12), O(166, 64, 22, "#c56bff", 11)],
                "0 0 230 150", "width:100%;flex:1;min-height:0")

    tips = "".join(f'<div class="tip"><i>&#10003;</i><span>{t}</span></div>' for t in (
        "Get three in a row to win.", "Block the AI from winning.",
        "Try both algorithms and compare."))

    css = ("<style>"
           ".sb{position:fixed;left:0;bottom:0;top:calc(86*var(--u));width:calc(321*var(--u));"
           "box-sizing:border-box;padding:calc(18*var(--u));padding-bottom:calc(100vh - 757*var(--u));display:flex;flex-direction:column;"
           "gap:calc(18*var(--u));overflow:hidden;background:#0b0826;border-right:2px solid #2d2260;"
           "color:#fff;font-size:clamp(11px,calc(17*var(--u)),17px);line-height:1.45}"
           ".sb .c{display:flex;flex-direction:column;min-height:0;box-sizing:border-box;padding:1em 1.2em;"
           "background:#160c3c;border:1px solid #43247e;border-radius:1em}"
           ".sb .hd{display:flex;align-items:center;gap:1em;font-size:1.15em}"
           ".sb .hd small{display:block;font-size:.8em;color:#d6d2ea}"
           ".sb .body{flex:1;display:flex;flex-direction:column;justify-content:center;gap:1em;color:#d6d2ea}"
           ".sb .tip{display:flex;align-items:center;gap:.7em}"
           ".sb .tip i{flex:none;width:1.2em;height:1.2em;border-radius:50%;background:#8b4dea;color:#fff;"
           "font-style:normal;font-size:.9em;display:flex;align-items:center;justify-content:center}"
           "@media(max-width:600px){.sb{width:calc(280*var(--u));font-size:clamp(10px,calc(14*var(--u)),14px)}}"
           "</style>")

    return (css + '<div class="sb">'
            '<div class="c" style="flex:1;background:linear-gradient(160deg,#24105a,#3a166e)">'
            + head("cup", "Tic-Tac-Toe AI", "Human vs AI") + tiles + "</div>"
            '<div class="c" style="flex:none">' + head("info", "Game Info")
            + '<div class="body">Play Tic-Tac-Toe against an AI using Minimax or '
              'Alpha-Beta Pruning and compare their performance.</div></div>'
            '<div class="c" style="flex:none">' + head("bulb", "Quick Tips")
            + f'<div class="body">{tips}</div></div></div>')


def win_strike(board, cells):
    wins = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]
    line = next((w for w in wins if board[w[0]] != EMPTY
                 and board[w[0]] == board[w[1]] == board[w[2]]), None)
    if line is None:
        return []

    human = board[line[0]] == HUMAN
    main, edge, core = ("#ffc63d", "#ff4fc3", "#fffbe8") if human else ("#27d3ff", "#7a5cff", "#effdff")

    centres = [(cells[i][0] + 72, cells[i][1] + 63) for i in line]
    (x1, y1), (x2, y2) = centres[0], centres[2]
    dx, dy = (x2 - x1) * .2, (y2 - y1) * .2
    ax, ay, bx, by = x1 - dx, y1 - dy, x2 + dx, y2 + dy
    d = f"M{ax} {ay}L{bx} {by}"

    css = (
        "<style>"
        ".beam{stroke-dasharray:100 200;animation:draw .55s cubic-bezier(.7,0,.2,1) both}"
        "@keyframes draw{0%{stroke-dashoffset:100;opacity:0}5%{opacity:1}100%{stroke-dashoffset:0}}"
        ".halo{animation:halo 1.6s .55s ease-in-out infinite alternate}"
        "@keyframes halo{from{opacity:.35}to{opacity:.95}}"
        ".head{opacity:0;animation:fly .55s cubic-bezier(.7,0,.2,1)}"
        f"@keyframes fly{{from{{transform:translate(0,0);opacity:1}}to{{transform:translate({bx-ax}px,{by-ay}px);opacity:1}}}}"
        ".shine{opacity:0;stroke-dasharray:8 200;animation:shine 2.2s .9s linear infinite}"
        "@keyframes shine{0%{stroke-dashoffset:8;opacity:1}60%,100%{stroke-dashoffset:-100;opacity:1}}"
        ".spark{opacity:0;stroke-dasharray:35 200;animation:spark .7s .5s ease-out}"
        "@keyframes spark{from{stroke-dashoffset:35;opacity:1}to{stroke-dashoffset:-100;opacity:0}}"
        ".hot{transform-box:fill-box;transform-origin:center;animation:hot 1.4s ease-in-out infinite both}"
        "@keyframes hot{0%,100%{transform:scale(1)}50%{transform:scale(1.14)}}"
        "@media(prefers-reduced-motion:reduce){.beam,.halo,.head,.shine,.spark,.hot{animation:none}}"
        "</style>"
    )

    defs = (
        "<defs>"
        f'<linearGradient id="wg" gradientUnits="userSpaceOnUse" x1="{ax}" y1="{ay}" x2="{bx}" y2="{by}">'
        f'<stop stop-color="{edge}"/><stop offset=".5" stop-color="{main}"/><stop offset="1" stop-color="{edge}"/>'
        "</linearGradient>"
        '<filter id="wb" filterUnits="userSpaceOnUse" x="400" y="110" width="750" height="790">'
        '<feGaussianBlur stdDeviation="11"/></filter>'
        "</defs>"
    )

    def stroke(color, width, cls, extra=""):
        return P(d, color, width, f'class="{cls}" pathLength="100" {extra}')

    out = [css, defs]

    for n, (cx, cy) in enumerate(centres):
        if human:
            shape = f'<g filter="url(#f)">{X(cx, cy, 33, main, 15)}</g>' + X(cx, cy, 33, core, 5)
        else:
            shape = neon_o(cx, cy)
        out.append(f'<g class="hot" style="animation-delay:{.2 + n * .18:.2f}s">{shape}</g>')

    out += [
        f'<g class="halo">{P(d, main, 34, "filter=" + chr(34) + "url(#wb)" + chr(34))}</g>',
        stroke("url(#wg)", 18, "beam"),
        stroke(core, 6, "beam"),
        stroke("#fff", 10, "shine"),
        f'<circle class="head" cx="{ax}" cy="{ay}" r="16" fill="#fff" filter="url(#f)"/>',
    ]

    for sx, sy in [(46, 0), (33, 33), (0, 46), (-33, 33), (-46, 0), (-33, -33), (0, -46), (33, -33)]:
        ray = f"M{bx + sx * .3} {by + sy * .3}L{bx + sx} {by + sy}"
        out.append(P(ray, main, 5, 'class="spark" pathLength="100"'))

    return out


def saved_popup(n):
    tick = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48">'
            '<circle cx="24" cy="24" r="22" fill="#22b84a" stroke="#7dffa0" stroke-width="2"/>'
            '<path d="M14 25L21 32L35 17" fill="none" stroke="#fff" stroke-width="5" '
            'stroke-linecap="round" stroke-linejoin="round"/></svg>')
    css = ("<style>"
        ".sv{position:fixed;z-index:20;box-sizing:border-box;overflow:hidden;display:flex;align-items:center;"
        "left:calc(50vw + 200*var(--u));top:calc(128*var(--u));width:calc(395*var(--u));height:calc(88*var(--u));"
        "padding:0 calc(14*var(--u));gap:calc(14*var(--u));color:#fff;font-family:Inter,'Segoe UI',Arial,sans-serif;"
        "background:linear-gradient(100deg,#0f4a32,#0a2a27 60%,#0b1f24);border:1px solid #35d66a;"
        "border-radius:calc(16*var(--u));box-shadow:0 0 calc(22*var(--u)) rgba(46,230,100,.45);"
        "animation:svlife 3s ease forwards}"
        ".sv b{display:block;font-size:calc(18*var(--u));line-height:1.3;white-space:nowrap}"
        ".sv span{display:block;font-size:calc(13.5*var(--u));color:#d5e9dd;line-height:1.5;white-space:nowrap}"
        ".sv details{position:absolute;right:calc(10*var(--u));top:calc(10*var(--u))}"
        ".sv summary{list-style:none;cursor:pointer;width:calc(28*var(--u));height:calc(28*var(--u));"
        "display:flex;align-items:center;justify-content:center;font-size:calc(22*var(--u));"
        "background:rgba(255,255,255,.1);border-radius:calc(8*var(--u))}"
        ".sv summary::-webkit-details-marker{display:none}"
        ".sv:has(details[open]){display:none}"
        "@keyframes svlife{0%{opacity:0;transform:translateX(40px)}10%,85%{opacity:1;transform:none}"
        "100%{opacity:0;transform:translateX(40px);visibility:hidden}}"
        "@media(max-width:700px){.sv{--u:min(1px,.24vw);left:auto;right:10px;top:10px}}"
        "</style>")
    tag = "div" if n % 2 else "section"
    return (css + f'<{tag} class="sv">'
            + _img(tick, "width:calc(46*var(--u));height:calc(46*var(--u));flex:none")
            + '<div><b>Settings Saved Successfully</b><span>Your game preferences have been updated.</span></div>'
              '<details><summary>&#215;</summary></details>'
            + f'</{tag}>')


# group: (svg x, svg y, svg width, top, screen fraction). top is in units of --w
HEADER   = {"logo": (60, 8, 320, .005, .6), "nav": (760, 8, 860, .14, 1)}
GAME     = {"mid": (400, 110, 750, .24, 1), "right": (1170, 115, 485, 1.30, 1),
            "side": (0, 765, 321, 2.89, .86)}
SETTINGS = {"s-head": (525, 95, 510, .24, 1), "s-algo": (242, 334, 518, .62, .96),
            "s-start": (803, 334, 518, 1.37, .96), "s-act": (479, 785, 603, 2.12, 1)}
S_HEIGHTS = {"s-head": 185, "s-algo": 390, "s-start": 390, "s-act": 80}
BUTTON_GROUP = {"reset": "side", "new_main": "side", "mm": "s-algo", "ab": "s-algo",
                "hu": "s-start", "ai": "s-start", "dflt": "s-act", "save": "s-act"}


def mobile_css(page, buttons):
    groups = {**HEADER, **GAME, **SETTINGS}

    def place(sel, x, y, w, h, group):
        gx, gy, gw, top, frac = groups[group]
        k = frac / gw
        # header stays fixed at the top, everything else scrolls under it
        stick = ("fixed!important;z-index:" + ("12" if sel.startswith(".st-key") else "11")
                 if group in HEADER else "absolute")
        return (f"{sel}{{position:{stick}!important;"
                f"left:calc(50vw + {(x - gx) * k - frac / 2:.5f}*var(--w))!important;"
                f"top:calc({top + (y - gy) * k:.5f}*var(--w))!important;"
                f"width:calc({w * k:.5f}*var(--w))!important;"
                f"height:calc({h * k:.5f}*var(--w))!important}}")

    css = place(".g-logo", 60, 8, 320, 68, "logo") + place(".g-nav", 760, 8, 860, 68, "nav")
    if page == "game":
        css += (place(".g-mid", 400, 110, 750, 790, "mid")
                + place(".g-right", 1170, 115, 485, 760, "right")
                + place(".g-side", 0, 765, 321, 160, "side"))
    if page == "settings":
        for name, (x, y, w, _, _) in SETTINGS.items():
            css += place(f".g-{name}", x, y, w, S_HEIGHTS[name], name)
    for key, x, y, w, h, *_ in buttons:
        group = BUTTON_GROUP.get(key, "nav" if key.startswith("n_") else "mid")
        css += place(f".st-key-{key}", x, y, w, h, group)
    height = {"game": 3.36, "settings": 2.3}.get(page)
    if height:
        css += f"[data-testid='stMainBlockContainer']{{min-height:calc({height}*var(--w))}}"

    return (
        "[class*='g-s-']{display:none!important}"
        "@media(max-width:1100px){"
        ":root{--w:min(100vw,600px)}"
        "[class*='g-s-']{display:block!important}.g-s-desk,.sb{display:none!important}"
        "[data-testid='stMainBlockContainer']{position:relative!important}"
        "[data-testid='stVerticalBlock'],[data-testid='stLayoutWrapper'],"
        "[data-testid='stElementContainer']:not([class*='st-key-']),"
        "[data-testid='stMarkdown'],[data-testid='stMarkdownContainer']{position:static!important}"
        ".topbar{height:calc(.23*var(--w))!important}"
        ".an,.ab,.hw{top:calc(.23*var(--w))!important;overflow:auto!important}"
        ".ab,.hw{font-size:clamp(12px,3.5vw,16px)!important}"
        ".ab .top,.hw .bottom{flex:none!important}"
        f"{css}}}"
    )


def render_game(page, restart, start_game, handle_click, optimal_moves):
    s = st.session_state
    s.setdefault("score", {HUMAN: 0, AI: 0, "Draw": 0})
    board  = s.board
    result = check_winner(board)

    def go(p):
        st.query_params["page"] = p

    if page == "settings":
        s.setdefault("draft_algo", s.algo)
        s.setdefault("draft_starter", s.starter)
    else:
        s.pop("draft_algo", None)
        s.pop("draft_starter", None)

    def pick(key, value):
        s[key] = value

    def default():
        s.draft_algo, s.draft_starter = "Minimax", "Human"

    def save():
        s.algo, s.starter = s.draft_algo, s.draft_starter
        restart()
        s.saved = True

    def reset():
        s.score = {HUMAN: 0, AI: 0, "Draw": 0}
        restart()

    logo = logo_parts()
    nav  = nav_parts(page)

    mid = [
        X(440, 147, 11, "#d9a0ff", 7), O(496, 147, 13, "#d9a0ff", 7),
        O(439, 202, 13, "#a855f7", 7), O(496, 202, 13, "#a855f7", 7),
        P("M467 126V225M414 175H520", "#9d7cff", 4),
        T(586, 180,
          'Tic<tspan fill="#a796dc">-</tspan>Tac<tspan fill="#a796dc">-</tspan>Toe <tspan fill="#b044ff">AI</tspan>',
          61, 441, weight=800),
        T(582, 220, "Human vs AI", 22, 127, "#a5a0c0", 400),
        P("M729 204V221", "#655f8c", 1.5),
        T(749, 220, "Minimax &amp; Alpha-Beta Pruning", 22, 311, "#a5a0c0", 400),
        R(435, 261, 283, 79, 18, "#110c33", "#453589"),
        I("user", 463, 283, "#c9a4ff", 1.1),
        T(518, 307, "You (Human)", 20, 118),
        X(674, 300, 12, "#e3a6ff", 6),
        '<circle cx="779" cy="300" r="31" fill="#2b2355"/>',
        T(779, 309, "VS", 24, weight=700, mid=True),
        R(840, 261, 281, 79, 18, "#110c33", "#453589"),
        I("bot", 869, 282, "#c9a4ff", 1.1),
        T(925, 307, f"AI ({s.algo})", 20, 115 if s.algo == "Minimax" else 138),
        O(1078, 300, 12, "#27cfff", 6),
        R(546, 377, 471, 413, 22, "#0b0826", "#9a7cff", 3.5),
    ]

    cells = [(557 + c*151.5, 388 + r*132, 145, 127) for r in range(3) for c in range(3)]
    for i, (cx, cy, cw, ch) in enumerate(cells):
        mid.append(R(cx, cy, cw, ch, 14, "#100c30", "#352970", 2))
        if board[i] == HUMAN:
            mid.append(f'<g filter="url(#f)">{X(cx+72, cy+63, 33, "#e79cff", 13)}</g>')
        elif board[i] == AI:
            mid.append(neon_o(cx+72, cy+63))

    mid += win_strike(board, cells)

    mid += [
        R(646, 825, 272, 62, 18, "url(#g)", "#b45cff", 2),
        I("play", 704, 841, s=.85), T(746, 863, "Start Game", 21, 116),
    ]

    if not s.started:
        status = "Press Start"
    elif s.ai_pending:
        status = "AI Turn"
    else:
        status = {HUMAN: "You Win!", AI: "AI Wins!", "Draw": "Draw"}.get(result, "Your Turn")
    status_w = {"You Win!": 122, "AI Wins!": 118, "Draw": 72, "Your Turn": 134, "AI Turn": 105, "Press Start": 150}[status]
    sx   = 1416 - (47 + status_w) / 2
    last = next((r for r in (s.comparison or []) if r["Algorithm"] == s.algo), None)

    right = [
        R(1182, 128, 462, 212, 18, "#0f0a2e", "#342867"),
        I("target", 1213, 153, "#c9a4ff"),
        T(1268, 177, "Game Status",     23, 138, weight=700),
        R(1219, 209, 394, 69, 14, "#321a78", "#6a3fc8"),
        I("user", sx, 227, "#e3b8ff"),
        T(sx + 47, 254, status, 29, weight=700),
        T(1328, 313, 'You are <tspan fill="#d98cff" font-weight="800">X</tspan>', 19, 83, weight=400),
        P("M1429 297V316", "#655f8c", 1.5),
        T(1448, 313, "AI is O",         19, 56,  weight=400),
        R(1182, 361, 462, 271, 18, "#0f0a2e", "#342867"),
        I("bars", 1213, 385, "#c9a4ff"),
        T(1268, 410, "Live Performance", 23, 187, weight=700),
        R(1212, 437, 409, 171, 12, "none", "#2d2459"),
        P("M1212 480H1621M1212 522H1621M1212 565H1621", "#2d2459", 1.5),
        R(1519, 446, 90, 27, 13, "#3a1c80"),
        T(1564, 465, s.algo, 17, mid=True, fill="#dcc4ff"),
    ]

    values = [f'{last["Nodes"]:,}', f'{last["Time (ms)"]:.4f} ms', last["Score"]] if last else ["0", "0.0000 ms", "0"]
    for y, label in [(465, "Algorithm"), (508, "Nodes Explored"), (550, "Execution Time"), (593, "Current Score")]:
        right.append(T(1226, y, label, 18, fill="#d6d2ea", weight=400))
    for y, v in zip((508, 550, 593), values):
        right.append(f'<text x="1608" y="{y}" font-size="18" fill="#fff" text-anchor="end">{v}</text>')

    right += [
        R(1182, 653, 462, 208, 18, "#0f0a2e", "#342867"),
        I("cup", 1213, 677, "#c9a4ff"),
        T(1268, 702, "Game Score", 23, 131, weight=700),
    ]
    for x, label, key, fill, line in [
        (1213, "You",   HUMAN,  "#26125c", "#5531a8"),
        (1356, "AI",    AI,     "#141a50", "#2f3c8c"),
        (1499, "Draws", "Draw", "#29264a", "#4f4a70"),
    ]:
        right += [
            R(x, 734, 123, 101, 14, fill, line),
            T(x+61, 767, label,        19, mid=True),
            T(x+61, 814, s.score[key], 34, mid=True, weight=800),
        ]

    buttons = [
        ("n_home",   780, 16, 120, 48, "R", go, ("home",)),
        ("n_play",   912, 16, 181, 48, "R", go, ("game",)),
        ("n_stats", 1124, 16, 160, 48, "R", go, ("analysis",)),
        ("n_about", 1314, 16, 125, 48, "R", go, ("about",)),
        ("n_set",   1451, 16, 160, 48, "R", go, ("settings",)),
    ]

    art = [img(logo, (60, 8, 320, 68), "L", "logo"), img(nav, (760, 8, 860, 68), "R", "nav")]

    side_bg = side_bar() if page == "game" else ""

    if page == "game":
        art += [img(mid, (400, 110, 750, 790), "C", "mid"), img(right, (1170, 115, 485, 760), "R", "right")]
        buttons += [(f"cell_{i}", *c, "C", handle_click, (i,)) for i, c in enumerate(cells)]
        buttons += [
            ("start",    646, 825, 272, 62, "C", start_game, ()),
            ("reset",     30, 775, 260, 60, "L", reset,      ()),
            ("new_main",  30, 851, 260, 62, "L", restart,    ()),
        ]
        side_buttons = [
            R(30, 775, 260, 60, 18, "#0e0a2c", "#8a7cc0", 2),
            I("redo", 88, 791, s=.85), T(127, 812, "Reset Game", 21, 110),
            R(30, 851, 260, 62, 18, "url(#g)", "#b45cff", 2),
            I("play", 91, 868, s=.85), T(132, 890, "New Game", 21, 106),
        ]
        art.append(img(side_buttons, (0, 765, 321, 160), "L", "side"))

    if page == "about":
        glow = ("<div style='position:fixed;inset:0;background:"
                "radial-gradient(ellipse 22% 42% at 0% 70%,#3d1178 0,transparent 100%),"
                "radial-gradient(ellipse 24% 36% at 100% 10%,#2e0d66 0,transparent 100%),#070320'></div>")
        bar = ("<div class='topbar' style='position:fixed;left:0;top:0;width:100vw;height:calc(85*var(--u));"
               "background:#0c0828;border-bottom:2px solid #4b2a8c'></div>")
        art = [glow, bar] + art
        art.append(about_page())

    if page == "how":
        art.append(how_page())

    if page == "settings":
        art = [wave_bg()] + art
        parts = settings_art(s.draft_algo, s.draft_starter)
        art.append(img(parts, (215, 95, 1132, 770), "C", "s-desk"))
        art += [img(parts, (x, y, w, S_HEIGHTS[name]), "C", name)
                for name, (x, y, w, _, _) in SETTINGS.items()]
        buttons += [
            ("mm",   263, 450, 475, 116, "C", pick, ("draft_algo",    "Minimax")),
            ("ab",   262, 584, 477, 118, "C", pick, ("draft_algo",    "Alpha-Beta")),
            ("hu",   825, 453, 475, 113, "C", pick, ("draft_starter", "Human")),
            ("ai",   825, 584, 475, 117, "C", pick, ("draft_starter", "AI")),
            ("dflt", 487, 793, 273,  64, "C", default, ()),
            ("save", 791, 793, 283,  64, "C", save,    ()),
        ]

    if s.pop("saved", False):
        s.toast_n = s.get("toast_n", 0) + 1
        art.append(saved_popup(s.toast_n))

    css  = "".join(
        f".st-key-{k}{{position:fixed!important;z-index:5;overflow:hidden;"
        f"{pos(x, y, w, h, a).replace(';', '!important;')}}}"
        for k, x, y, w, h, a, _, _ in buttons
    )
    inner = ",".join(f".st-key-{b[0]} div" for b in buttons)
    keys  = ",".join(f".st-key-{b[0]} button" for b in buttons)
    hover = ",".join(f".st-key-{b[0]} button:hover" for b in buttons)

    st.markdown(
        "<style>"
        ":root{--u:min(calc(100vw / 1672),calc(100vh / 941))}"
        "@media(max-width:1100px){:root{--u:min(calc(100vw / 1200),calc(100vh / 941))}}"
        "@media(max-width:800px){:root{--u:min(calc(100vw / 900),calc(100vh / 941))}}"
        "@media(max-width:600px){:root{--u:min(calc(100vw / 700),calc(100vh / 1100))}}"
        "@media(max-width:480px){:root{--u:min(calc(100vw / 600),calc(100vh / 1200))}}"
        ".stApp{background:radial-gradient(ellipse at 15% 105%,#5a149c 0,transparent 35%),"
        "radial-gradient(ellipse at 105% 5%,#3c1080 0,transparent 30%),"
        "radial-gradient(ellipse at 30% 50%,#22085c 0,transparent 40%),#060419}"
        "header,[data-testid='stHeader'],[data-testid='stSidebar']{display:none!important}"
        "[data-testid='stMainBlockContainer']{padding:0!important;max-width:100%!important}"
        "body,html{overflow-x:hidden}"
        f"{css}"
        ".topbar{z-index:10!important}.g-logo,.g-nav{z-index:11!important}"
        "[class*='st-key-n_']{z-index:12!important}"
        f"{inner}{{width:100%!important;height:100%!important;margin:0!important;padding:0!important}}"
        f"{keys}{{width:100%!important;height:100%!important;min-height:0!important;"
        "margin:0!important;padding:0!important;background:transparent!important;"
        "border:0!important;border-radius:14px!important;color:transparent!important;cursor:pointer}"
        f"{hover}{{background:rgba(255,255,255,.12)!important}}"
        f"{mobile_css(page, buttons)}"
        "</style>"
        "<div class='topbar' style='position:fixed;left:0;top:0;width:100vw;height:calc(85*var(--u));"
        "background:#0c0828;border-bottom:2px solid #4b2a8c;z-index:10'></div>"
        + side_bg
        + "".join(art),
        unsafe_allow_html=True,
    )

    for k, *_, callback, args in buttons:
        st.button(k, key=k, on_click=callback, args=args)

    if page == "analysis":
        st.markdown(analysis_page(s.get("history", []), board, s.algo, optimal_moves),
                    unsafe_allow_html=True)
