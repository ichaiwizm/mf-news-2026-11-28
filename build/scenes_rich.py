"""Richer drawn panel scenes (246x132 viewBox) for STYLE B v2: people, vehicles, landmarks, depth.

Every scene is hand-built from simple SVG primitives below; nothing is traced or copied.
"""

W, H = 246, 132


def svg(sid, body, sky=("#bcd8ee", "#eef5fb")):
    return (
        f'<svg viewBox="0 0 {W} {H}" width="100%" height="100%" preserveAspectRatio="xMidYMid slice" '
        f'xmlns="http://www.w3.org/2000/svg" font-family="Inter">'
        f'<defs><linearGradient id="{sid}s" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0" stop-color="{sky[0]}"/><stop offset="1" stop-color="{sky[1]}"/></linearGradient></defs>'
        f'<rect width="{W}" height="{H}" fill="url(#{sid}s)"/>{body}</svg>'
    )


def person(x, y, s=1.0, shirt="#2f5d8a", legs="#333", skin="#c99a72", arm=None):
    """Standing figure, feet at (x, y), about 22*s tall. arm: 'up' raises right arm."""
    h = lambda v: v * s
    out = [
        f'<path d="M{x-h(3):.1f} {y:.1f}l{h(1):.1f} {-h(9):.1f}h{h(4):.1f}l{h(1):.1f} {h(9):.1f}" fill="none" stroke="{legs}" stroke-width="{h(2.2):.1f}" stroke-linecap="round"/>',
        f'<path d="M{x-h(4.5):.1f} {y-h(8):.1f}v{-h(7):.1f}q0 {-h(3):.1f} {h(4.5):.1f} {-h(3):.1f}q{h(4.5):.1f} 0 {h(4.5):.1f} {h(3):.1f}v{h(7):.1f}z" fill="{shirt}"/>',
        f'<circle cx="{x:.1f}" cy="{y-h(20.5):.1f}" r="{h(2.9):.1f}" fill="{skin}"/>',
    ]
    if arm == "up":
        out.append(f'<path d="M{x+h(4):.1f} {y-h(16):.1f}l{h(4):.1f} {-h(7):.1f}" stroke="{shirt}" stroke-width="{h(2.2):.1f}" stroke-linecap="round"/>')
    return "".join(out)


def block(x, y, w, h, col="#c9d2da", win="#8fb0c8", lit=None, rows=None):
    """Building with window grid; base at y."""
    out = [f'<rect x="{x}" y="{y-h}" width="{w}" height="{h}" fill="{col}" stroke="#55606a" stroke-width=".6"/>']
    rows = rows or max(1, int((h - 6) // 9))
    cols = max(1, int((w - 4) // 7))
    for r in range(rows):
        for c in range(cols):
            wx = x + 3 + c * ((w - 6) / cols)
            wy = y - h + 4 + r * 9
            fill = lit if (lit and (r * 3 + c) % 4 == 0) else win
            out.append(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{(w - 6) / cols - 2.5:.1f}" height="4.5" fill="{fill}"/>')
    return "".join(out)


def smoke(x, y, s=1.0, col="#6f6f6f", op=0.75):
    return (
        f'<g opacity="{op}" fill="{col}"><circle cx="{x}" cy="{y}" r="{8*s}"/><circle cx="{x+9*s}" cy="{y-7*s}" r="{10*s}"/>'
        f'<circle cx="{x+20*s}" cy="{y-15*s}" r="{12*s}"/><circle cx="{x+33*s}" cy="{y-22*s}" r="{11*s}"/></g>'
    )


def flame(x, y, s=1.0):
    return (
        f'<path d="M{x} {y}c{-6*s} {-6*s} {-2*s} {-12*s} {1*s} {-20*s}c{2*s} {6*s} {7*s} {8*s} {6*s} {14*s}c{3*s} {-2*s} {3*s} {-5*s} {3*s} {-7*s}c{3*s} {5*s} {2*s} {11*s} {-3*s} {13*s}z" fill="#ef6b1f"/>'
        f'<path d="M{x+2*s} {y}c{-3*s} {-3*s} {-1*s} {-7*s} {1*s} {-11*s}c{1*s} {4*s} {4*s} {5*s} {3*s} {9*s}z" fill="#f8c74a"/>'
    )


def palm(x, y, s=1.0):
    return (
        f'<path d="M{x} {y}q{2*s} {-18*s} {-1*s} {-34*s}" stroke="#6b4f2a" stroke-width="{2.4*s}" fill="none"/>'
        f'<g fill="#2e7d4a"><path d="M{x-1*s} {y-34*s}q{-12*s} {-2*s} {-16*s} {6*s}q{8*s} {-6*s} {16*s} {-6*s}z"/>'
        f'<path d="M{x-1*s} {y-34*s}q{12*s} {-3*s} {17*s} {5*s}q{-9*s} {-6*s} {-17*s} {-5*s}z"/>'
        f'<path d="M{x-1*s} {y-34*s}q{-4*s} {-9*s} {-12*s} {-10*s}q{8*s} {3*s} {12*s} {10*s}z"/>'
        f'<path d="M{x-1*s} {y-34*s}q{5*s} {-9*s} {13*s} {-9*s}q{-8*s} {3*s} {-13*s} {9*s}z"/></g>'
    )


def truck(x, y, body="#c0392b", label=""):
    return (
        f'<rect x="{x}" y="{y-16}" width="34" height="12" rx="1.5" fill="{body}"/>'
        f'<path d="M{x+34} {y-4}v-10h7l5 5v5z" fill="{body}"/><rect x="{x+36}" y="{y-13}" width="5" height="4" fill="#cfe3f2"/>'
        f'<circle cx="{x+8}" cy="{y-3}" r="3.4" fill="#222"/><circle cx="{x+38}" cy="{y-3}" r="3.4" fill="#222"/>'
        + (f'<text x="{x+17}" y="{y-7.5}" text-anchor="middle" font-size="5.5" font-weight="900" fill="#fff">{label}</text>' if label else "")
    )


# --------------------------------------------------------------------------- 1 Taiwan
def taiwan():
    b = []
    b.append('<path d="M0 104h246v28H0z" fill="#c9c2b2"/>')
    b.append(block(0, 104, 22, 34, "#b8c4cf") + block(24, 104, 18, 46, "#aebbc7") + block(150, 104, 20, 30, "#b8c4cf"))
    # Taipei 101
    t = '<g fill="#4f6a80" stroke="#2e4253" stroke-width=".6">'
    t += '<path d="M60 104V70h22v34z"/>'
    for i in range(6):
        y = 70 - i * 9
        t += f'<path d="M58 {y}l4 -9h18l4 9z"/>'
    t += '<rect x="68" y="10" width="6" height="7"/><rect x="70.2" y="0" width="1.6" height="11"/></g>'
    b.append(t)
    b.append('<g fill="#9fc0d8">' + "".join(f'<rect x="{63+c*5}" y="{74+r*7}" width="3" height="4"/>' for r in range(4) for c in range(4)) + "</g>")
    # polling station + queue
    b.append('<rect x="96" y="70" width="62" height="34" fill="#f1ece2" stroke="#55606a" stroke-width=".8"/>')
    b.append('<rect x="96" y="64" width="62" height="8" fill="#b3202e"/><text x="127" y="70.5" text-anchor="middle" font-size="6" font-weight="900" fill="#fff">POLLING STATION</text>')
    b.append('<rect x="118" y="82" width="18" height="22" fill="#7b6a52"/>')
    cols = ["#1d4fa0", "#1f8a4c", "#d0611a", "#6b3fa0", "#2f5d8a", "#b3202e"]
    b.append("".join(person(102 + i * 9.5, 124, 0.95, cols[i % 6], skin=["#e0b48c", "#c99a72", "#a87850"][i % 3]) for i in range(6)))
    # ballot box with hand-drop ballot
    b.append('<rect x="160" y="102" width="26" height="20" rx="2" fill="#fff" stroke="#222" stroke-width="1.2"/><rect x="166" y="105" width="14" height="2.6" fill="#222"/>')
    b.append('<g transform="rotate(-10 173 96)"><rect x="167" y="86" width="12" height="16" fill="#fff" stroke="#222"/><path d="M169.5 93l2.5 2.5 5-5" fill="none" stroke="#b3202e" stroke-width="1.6"/></g>')
    # result bar card
    b.append('<rect x="186" y="8" width="56" height="66" rx="3" fill="#fff" stroke="#333" stroke-width=".8"/>')
    b.append('<text x="214" y="17" text-anchor="middle" font-size="6.2" font-weight="900" fill="#333">22 LOCAL CHIEFS</text>')
    b.append('<rect x="191" y="22" width="20" height="40" fill="#1d4fa0"/><rect x="213" y="40" width="20" height="22" fill="#1f8a4c"/>'
             '<rect x="235" y="58" width="4" height="4" fill="#888"/>')
    b.append('<rect x="191" y="22" width="20" height="40" fill="#1d4fa0"/>')
    b.append('<text x="201" y="36" text-anchor="middle" font-size="10" font-weight="900" fill="#fff">11</text>'
             '<text x="223" y="54" text-anchor="middle" font-size="10" font-weight="900" fill="#fff">10</text>'
             '<text x="201" y="70" text-anchor="middle" font-size="6" font-weight="900" fill="#1d4fa0">KMT</text>'
             '<text x="223" y="70" text-anchor="middle" font-size="6" font-weight="900" fill="#1f8a4c">DPP</text>')
    b.append('<text x="4" y="128" font-size="6.5" font-weight="900" fill="#333">TAIPEI</text>')
    return svg("tw", "".join(b), ("#f6c98a", "#fbeedb"))


# --------------------------------------------------------------------------- 2 Ukraine
def ukraine():
    b = ['<path d="M0 108h246v24H0z" fill="#8d8a80"/>']
    b.append(block(0, 108, 40, 70, "#c4c9cc", lit="#f2d27a") + block(44, 108, 30, 54, "#b5bcc1", lit="#f2d27a"))
    # damaged block
    b.append('<path d="M80 108V48h46v20l-6-4-5 8-6-10-5 6-4-4-4 8-6-6v42z" fill="#a9a297" stroke="#55606a" stroke-width=".7"/>')
    b.append('<g fill="#3b3b3b">' + "".join(f'<rect x="{84+c*10}" y="{56+r*10}" width="6" height="5"/>' for r in range(5) for c in range(4) if not (r < 1 and c > 1)) + "</g>")
    b.append(smoke(100, 52, 1.2, "#5f5f5f", .8) + flame(98, 66, 0.9) + flame(110, 72, 0.7))
    b.append('<path d="M76 108l10-8 8 6 10-10 12 8 10-6 4 10z" fill="#7c766b"/>')
    b.append(block(150, 108, 34, 62, "#c4c9cc", lit="#f2d27a") + block(188, 108, 26, 44, "#b5bcc1") + block(216, 108, 30, 58, "#c4c9cc", lit="#f2d27a"))
    # drone
    b.append('<g transform="translate(18,14)"><path d="M0 10l20-4 20 4-20 4z" fill="#2b2b2b"/><path d="M17 2h6v16h-6z" fill="#2b2b2b"/><path d="M-6 10h-6" stroke="#2b2b2b" stroke-width="2"/></g>')
    b.append('<path d="M58 30l32 22" stroke="#b3202e" stroke-width="1.3" stroke-dasharray="3 3"/>')
    # rescuers + fire engine
    b.append(truck(150, 126, "#c0392b", "RESCUE"))
    b.append(person(120, 126, 1.0, "#e0a020", "#2b2b2b", "#c99a72") + person(132, 126, 1.0, "#e0a020", "#2b2b2b", "#e0b48c", arm="up"))
    b.append('<path d="M122 112h12" stroke="#fff" stroke-width="3"/>')
    b.append('<text x="4" y="129" font-size="6.5" font-weight="900" fill="#fff">NIZHYN</text>')
    return svg("ua", "".join(b), ("#6e7d95", "#d9c6a8"))


# --------------------------------------------------------------------------- 3 Riyadh
def riyadh():
    b = []
    b.append('<g fill="#fff" opacity=".8">' + "".join(f'<circle cx="{x}" cy="{y}" r=".8"/>' for x, y in [(20, 10), (60, 22), (110, 8), (150, 18), (200, 30), (232, 12), (90, 40)]) + "</g>")
    # Kingdom-Centre-like tower (generic bottle-opener shape)
    b.append('<path d="M150 112V40c0-18 6-28 16-34 10 6 16 16 16 34v72z" fill="#33465c" stroke="#7fa3c4" stroke-width=".8"/>')
    b.append('<path d="M156 30c2-12 6-18 10-20 4 2 8 8 10 20z" fill="#0f1a2b"/><path d="M155 34h22" stroke="#7fa3c4" stroke-width="1.2"/>')
    b.append(block(100, 112, 28, 40, "#2b3a4d", win="#3c5670", lit="#f2d27a") + block(130, 112, 18, 56, "#25344a", win="#3c5670", lit="#f2d27a")
             + block(186, 112, 26, 48, "#2b3a4d", win="#3c5670", lit="#f2d27a") + block(214, 112, 32, 34, "#25344a", win="#3c5670", lit="#f2d27a")
             + block(64, 112, 34, 30, "#25344a", win="#3c5670", lit="#f2d27a"))
    # incoming missile + interceptor trails + burst
    b.append('<path d="M0 6l58 34" stroke="#9aa" stroke-width="1.2" stroke-dasharray="2 3"/>')
    b.append('<path d="M40 112C44 80 52 56 66 44" stroke="#f1f1f1" stroke-width="1.6" fill="none" opacity=".85"/>')
    b.append('<path d="M86 112C80 84 74 62 68 46" stroke="#f1f1f1" stroke-width="1.6" fill="none" opacity=".85"/>')
    b.append('<circle cx="66" cy="42" r="14" fill="#f8c74a" opacity=".55"/><circle cx="66" cy="42" r="8" fill="#ef6b1f"/><circle cx="66" cy="42" r="4" fill="#fff6c8"/>')
    b.append('<g stroke="#f8c74a" stroke-width="1.4">' + "".join(f'<path d="M{66+18*dx} {42+18*dy}l{6*dx} {6*dy}"/>' for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1), (.7, .7), (-.7, -.7), (.7, -.7), (-.7, .7)]) + "</g>")
    # ground + launcher truck
    b.append('<path d="M0 112h246v20H0z" fill="#c9a96e"/>')
    b.append('<rect x="14" y="110" width="44" height="10" fill="#6b6a4a"/><circle cx="22" cy="122" r="4" fill="#222"/><circle cx="50" cy="122" r="4" fill="#222"/>'
             '<path d="M20 110l26-14 4 6-26 14z" fill="#5a5a3c"/><path d="M58 112h8v8h-8z" fill="#6b6a4a"/>')
    b.append('<text x="242" y="128" text-anchor="end" font-size="6.5" font-weight="900" fill="#3b2a10">RIYADH</text>')
    b.append('<text x="88" y="38" font-size="7" font-weight="900" fill="#f8c74a">INTERCEPTED</text>')
    return svg("ry", "".join(b), ("#0f1c33", "#3a4f74"))


# --------------------------------------------------------------------------- 4 Gaza
def gaza():
    b = ['<path d="M0 110h246v22H0z" fill="#d7c7a6"/>']
    b.append('<path d="M0 110V72h20v-8h14v46zM196 110V60h24v10h26v40z" fill="#c4b79c" stroke="#8a7c62" stroke-width=".6"/>')
    # clinic
    b.append('<rect x="56" y="54" width="110" height="56" fill="#f3efe6" stroke="#6b604c" stroke-width=".9"/>')
    b.append('<rect x="56" y="46" width="110" height="10" fill="#e7e1d3" stroke="#6b604c" stroke-width=".6"/>')
    b.append('<text x="111" y="54" text-anchor="middle" font-size="7" font-weight="900" fill="#b3202e">CLINIC</text>')
    b.append('<rect x="100" y="78" width="22" height="32" fill="#6f6456"/>')
    b.append("".join(f'<rect x="{64+i*26}" y="62" width="14" height="10" fill="#9fb3c2"/>' for i in (0, 1, 3)))
    b.append('<path d="M138 62h14v10h-14z" fill="#333"/><path d="M134 58l8 6 6-4 6 6" fill="none" stroke="#6b604c"/>')
    b.append('<rect x="168" y="58" width="16" height="16" fill="#fff" stroke="#b3202e"/><path d="M176 61v10M171 66h10" stroke="#b3202e" stroke-width="3"/>')
    # rubble + smoke
    b.append('<path d="M150 110l6-10 8 4 6-8 10 6 8 8z" fill="#a39479"/>' + smoke(150, 44, 1.0, "#7a7a7a", .6))
    # drone
    b.append('<g transform="translate(26,14)"><path d="M0 6h30" stroke="#333" stroke-width="2"/><path d="M10 3h10v6H10z" fill="#333"/><path d="M15 9v4" stroke="#333"/></g>')
    # people / mourners and ambulance
    b.append(person(36, 126, 1.0, "#5c6f7d", skin="#b88a64") + person(46, 126, 1.0, "#8a5a44", skin="#a87850") + person(196, 126, 1.0, "#3f5a3f", skin="#b88a64", arm="up"))
    b.append('<g transform="translate(206,0)"><rect x="0" y="108" width="34" height="14" rx="2" fill="#fff" stroke="#333" stroke-width=".7"/>'
             '<path d="M14 111v8M10 115h8" stroke="#b3202e" stroke-width="2.4"/><circle cx="7" cy="123" r="3.4" fill="#222"/><circle cx="27" cy="123" r="3.4" fill="#222"/></g>')
    b.append('<text x="4" y="129" font-size="6.5" font-weight="900" fill="#5a4a30">GAZA CITY</text>')
    return svg("gz", "".join(b), ("#e9d9bc", "#f7efe0"))


# --------------------------------------------------------------------------- 5 Ebola
def ebola():
    b = ['<path d="M0 104h246v28H0z" fill="#8a6a42"/>']
    # forest
    b.append('<g fill="#2f6b3a">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(10, 70, 18), (34, 60, 20), (62, 72, 16), (200, 66, 20), (228, 58, 22), (246, 74, 16)]) + "</g>")
    b.append('<g fill="#3f8a4c">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in [(22, 82, 14), (50, 86, 12), (214, 84, 14), (238, 88, 12)]) + "</g>")
    # treatment tent
    b.append('<path d="M70 104l20-44h70l20 44z" fill="#f4f4f0" stroke="#666" stroke-width=".9"/><path d="M90 60l-6 44M160 60l6 44" stroke="#bbb"/>')
    b.append('<rect x="112" y="70" width="26" height="26" fill="#fff" stroke="#b3202e" stroke-width="1.2"/><path d="M125 74v18M116 83h18" stroke="#b3202e" stroke-width="5"/>')
    b.append('<rect x="80" y="44" width="90" height="11" rx="2" fill="#1d4a2a"/><text x="125" y="52" text-anchor="middle" font-size="6.5" font-weight="900" fill="#fff">EBOLA TREATMENT CENTRE</text>')
    # health workers in PPE
    def ppe(x, y, flip=False):
        return (
            f'<path d="M{x-6} {y}v-18q0-6 6-6t6 6v18z" fill="#f7f7f7" stroke="#888" stroke-width=".6"/>'
            f'<circle cx="{x}" cy="{y-28}" r="5" fill="#f7f7f7" stroke="#888" stroke-width=".6"/>'
            f'<rect x="{x-4}" y="{y-30}" width="8" height="3.4" rx="1.5" fill="#6aa9d8"/>'
            f'<path d="M{x+6} {y-16}l5 {"-4" if flip else "4"}" stroke="#1f6fb2" stroke-width="2.6" stroke-linecap="round"/>'
            f'<path d="M{x-6} {y-16}l-4 5" stroke="#1f6fb2" stroke-width="2.6" stroke-linecap="round"/>'
            f'<rect x="{x-6}" y="{y-2}" width="12" height="3" fill="#ffd34a"/>'
        )
    b.append(ppe(56, 124) + ppe(196, 124, True) + ppe(176, 124))
    # sprayer + bucket
    b.append('<rect x="206" y="112" width="8" height="10" fill="#2b6cb0"/>')
    b.append('<text x="4" y="129" font-size="6.5" font-weight="900" fill="#fff">DR CONGO</text>')
    return svg("eb", "".join(b), ("#9fd1e8", "#e8f4ea"))


# --------------------------------------------------------------------------- 6 LA quake
def quake():
    b = []
    # ocean with epicentre rings
    b.append('<path d="M0 86h120v46H0z" fill="#4f94c8"/>')
    b.append('<g fill="none" stroke="#fff" stroke-width="1">' + "".join(f'<ellipse cx="40" cy="108" rx="{r*1.8}" ry="{r*0.6}" opacity="{1-r/40:.2f}"/>' for r in (6, 14, 22, 30)) + "</g>")
    b.append('<circle cx="40" cy="108" r="3" fill="#b3202e"/><text x="40" y="100" text-anchor="middle" font-size="7.5" font-weight="900" fill="#fff">M5.0</text>')
    b.append('<path d="M110 132l10-46h126v46z" fill="#d8c79c"/>')
    # LA skyline
    b.append(block(150, 86, 14, 44, "#9fb0bf") + block(166, 86, 12, 56, "#8fa2b3") + block(180, 86, 16, 38, "#9fb0bf") + block(198, 86, 10, 50, "#8fa2b3") + block(210, 86, 14, 30, "#9fb0bf"))
    b.append(palm(132, 88, .9) + palm(236, 90, .8))
    # LAX theme-building-like arches (generic)
    b.append('<path d="M150 120q14-34 28 0M156 120q8-30 16 0" fill="none" stroke="#f4f4f4" stroke-width="3"/><ellipse cx="164" cy="98" rx="11" ry="3.2" fill="#f4f4f4" stroke="#666" stroke-width=".6"/>')
    # terminal with cracked windows
    b.append('<rect x="182" y="106" width="60" height="18" fill="#e9eef2" stroke="#666" stroke-width=".7"/>')
    b.append("".join(f'<rect x="{185+i*9.5}" y="109" width="7" height="9" fill="#8fb6d4"/>' for i in range(6)))
    b.append('<path d="M196 109l3 4-2 3 3 3M215 109l-2 4 3 3-2 3" stroke="#b3202e" stroke-width="1" fill="none"/>')
    b.append('<text x="212" y="130" text-anchor="middle" font-size="6.5" font-weight="900" fill="#333">LAX</text>')
    # shake lines + seismograph card
    b.append('<path d="M146 60c3-3 5 3 8 0M200 30c3-3 5 3 8 0M222 52c3-3 5 3 8 0" stroke="#b3202e" stroke-width="1.2" fill="none"/>')
    b.append('<rect x="6" y="8" width="104" height="44" rx="3" fill="#fff" stroke="#333" stroke-width=".8"/>')
    b.append('<path d="M10 32h12l3-6 3 12 3-24 4 32 3-26 3 18 3-10 3 6h50" fill="none" stroke="#b3202e" stroke-width="1.5" stroke-linejoin="round"/>')
    b.append('<text x="12" y="17" font-size="7" font-weight="900" fill="#333">USGS</text><text x="106" y="48" text-anchor="end" font-size="6.5" font-weight="800" fill="#333">80+ aftershocks</text>')
    return svg("la", "".join(b), ("#f3b97a", "#fde9cf"))


# --------------------------------------------------------------------------- 7 Victoria
def victoria():
    b = ['<path d="M0 104h246v28H0z" fill="#3f6f9f"/>']
    # Melbourne skyline with a tall gold-topped tower
    b.append(block(130, 104, 16, 50, "#8ea2b6") + block(148, 104, 14, 64, "#7e93a8") + block(182, 104, 18, 46, "#8ea2b6") + block(202, 104, 14, 58, "#7e93a8") + block(218, 104, 26, 38, "#8ea2b6"))
    b.append('<path d="M164 104V18h16v86z" fill="#5d6f82"/><path d="M164 18h16v14h-16z" fill="#e5c158"/><path d="M171 18V6" stroke="#5d6f82" stroke-width="1.4"/>')
    # stage, podium and winner
    b.append('<rect x="20" y="96" width="92" height="12" fill="#1d4fa0"/><text x="66" y="104.5" text-anchor="middle" font-size="6.5" font-weight="900" fill="#fff">VICTORIA VOTES 2026</text>')
    b.append('<rect x="56" y="78" width="20" height="18" fill="#2a3f63"/>' + person(66, 80, 1.15, "#1d4fa0", "#222", "#e8c09a", arm="up"))
    # confetti
    b.append('<g>' + "".join(f'<rect x="{x}" y="{y}" width="3" height="1.6" fill="{c}" transform="rotate({x%60} {x} {y})"/>' for x, y, c in [(30, 20, "#1d4fa0"), (44, 34, "#f4c96b"), (58, 14, "#b3202e"), (82, 26, "#1d4fa0"), (96, 12, "#f4c96b"), (110, 36, "#1d4fa0"), (24, 50, "#f4c96b"), (90, 50, "#b3202e"), (120, 22, "#1d4fa0")]) + "</g>")
    # crowd
    cols = ["#1d4fa0", "#2f5d8a", "#e0a020", "#1d4fa0", "#6b3fa0", "#1d4fa0", "#c0392b", "#1d4fa0", "#2f5d8a", "#1d4fa0", "#e0a020", "#1d4fa0"]
    b.append("".join(person(8 + i * 11, 132, 0.95, cols[i], skin=["#e8c09a", "#c99a72", "#a87850"][i % 3], arm="up" if i % 3 == 0 else None) for i in range(12)))
    b.append('<text x="242" y="128" text-anchor="end" font-size="6.5" font-weight="900" fill="#fff">MELBOURNE</text>')
    return svg("vic", "".join(b), ("#8ec5ea", "#eaf5fc"))


# --------------------------------------------------------------------------- 8 Crete
def crete():
    b = []
    b.append('<path d="M120 70c18-26 40-40 66-38 24 2 40 14 60 30v10z" fill="#a89a7a"/><path d="M150 54c12-10 24-14 38-12" stroke="#fff" stroke-width="3" fill="none" opacity=".7"/>')
    b.append('<path d="M110 72c20-12 44-16 70-12 24 3 44 6 66 4v10H110z" fill="#c9b98e"/>')
    b.append('<text x="196" y="66" text-anchor="middle" font-size="7" font-weight="900" fill="#4a3c20">CRETE</text>')
    b.append('<path d="M0 72h246v60H0z" fill="#3d85bd"/>')
    b.append('<g stroke="#fff" stroke-width=".8" fill="none" opacity=".7">' + "".join(f'<path d="M{x} {y}c4-2 6 2 10 0s6 2 10 0"/>' for x, y in [(8, 84), (60, 80), (150, 86), (200, 96), (20, 120), (120, 126), (190, 122)]) + "</g>")
    # overcrowded boat with life jackets
    b.append('<path d="M14 104l8 14h86l12-14z" fill="#8a5a36" stroke="#3a2614" stroke-width=".9"/><path d="M22 110h92" stroke="#c9a25f" stroke-width="1.6"/>')
    heads = "".join(
        f'<path d="M{x-4} 104v-8q0-3 4-3t4 3v8z" fill="#ef6b1f"/><circle cx="{x}" cy="90" r="2.8" fill="{s}"/>'
        for x, s in zip(range(24, 112, 8), ["#5a3a24", "#a87850", "#5a3a24", "#c99a72", "#5a3a24", "#a87850", "#5a3a24", "#a87850", "#c99a72", "#5a3a24", "#a87850"])
    )
    b.append(heads)
    # coast guard vessel
    b.append('<path d="M150 104l6 12h70l10-12z" fill="#f2f2f2" stroke="#333" stroke-width=".8"/><rect x="170" y="90" width="34" height="14" fill="#f2f2f2" stroke="#333" stroke-width=".8"/>'
             '<rect x="174" y="93" width="8" height="5" fill="#2f5d8a"/><rect x="186" y="93" width="8" height="5" fill="#2f5d8a"/><path d="M156 108h76" stroke="#1d4fa0" stroke-width="2.4"/>'
             '<path d="M196 90V80" stroke="#333"/><path d="M196 80h8v5h-8z" fill="#1d4fa0"/>')
    b.append('<text x="190" y="128" text-anchor="middle" font-size="6.5" font-weight="900" fill="#fff">COAST GUARD</text>')
    b.append('<path d="M124 104c6-2 10 2 16 0" stroke="#fff" stroke-width="1" fill="none"/>')
    b.append('<text x="6" y="22" font-size="7" font-weight="900" fill="#1f3f5f">FROM LIBYA</text>')
    return svg("cr", "".join(b), ("#9fd1f2", "#e3f1fa"))


RICH = {
    "taiwan": taiwan(),
    "ukraine": ukraine(),
    "riyadh": riyadh(),
    "gaza": gaza(),
    "ebola": ebola(),
    "quake": quake(),
    "victoria": victoria(),
    "crete": crete(),
}


# --------------------------------------------------------------------------- 9 Palmeiras
def libertadores():
    b = []
    # floodlights
    for x in (18, 228):
        b.append(f'<path d="M{x} 70V14" stroke="#555" stroke-width="2"/><rect x="{x-9}" y="6" width="18" height="9" fill="#fffbe0" stroke="#555"/>'
                 f'<path d="M{x-9} 15L{x-40 if x < 100 else x+40} 90L{x+20 if x < 100 else x-20} 90z" fill="#fffbe0" opacity=".12"/>')
    # stands with green crowd
    b.append('<path d="M0 46h246v40H0z" fill="#20352a"/>')
    b.append('<g>' + "".join(f'<circle cx="{4+i*6.2:.1f}" cy="{52+(i%3)*9}" r="2.4" fill="{["#1f8a4c","#f4f4f4","#2fae5f"][i%3]}"/>' for i in range(40)) + "</g>")
    b.append('<path d="M0 84h246v48H0z" fill="#2f8f46"/><path d="M0 96h246M0 112h246" stroke="#3aa356" stroke-width="6"/>')
    # scoreboard
    b.append('<rect x="70" y="8" width="106" height="26" rx="3" fill="#111" stroke="#f4c96b"/>'
             '<text x="123" y="19" text-anchor="middle" font-size="7.5" font-weight="900" fill="#fff">PALMEIRAS 1-0 ESTUDIANTES</text>'
             '<text x="123" y="30" text-anchor="middle" font-size="6.5" font-weight="800" fill="#f4c96b">COPA LIBERTADORES FINAL</text>')
    # players in green lifting trophy
    def player(x, y, arm=None):
        return person(x, y, 1.35, "#13753a", "#f4f4f4", ["#c99a72", "#a87850", "#e0b48c"][int(x) % 3], arm)
    b.append("".join(player(x, 124, "up" if i in (1, 3, 5) else None) for i, x in enumerate((70, 86, 102, 144, 160, 176))))
    b.append('<g transform="translate(110,52)"><path d="M0 4h26v12c0 9-6 14-13 14S0 25 0 16z" fill="#e5c158" stroke="#7a5d12"/>'
             '<path d="M0 8h-6c0 7 3 10 8 10M26 8h6c0 7-3 10-8 10" fill="none" stroke="#7a5d12" stroke-width="1.6"/>'
             '<path d="M10 30h6v8h-6zM5 38h16v5H5z" fill="#7a5d12"/></g>')
    b.append(person(123, 124, 1.45, "#13753a", "#f4f4f4", "#a87850", arm="up"))
    b.append('<path d="M127 102l-6 -14" stroke="#13753a" stroke-width="3" stroke-linecap="round"/>')
    b.append('<g>' + "".join(f'<rect x="{x}" y="{y}" width="3.4" height="1.8" fill="{c}" transform="rotate({x%50} {x} {y})"/>' for x, y, c in
             [(40, 40, "#2fae5f"), (60, 52, "#fff"), (90, 44, "#2fae5f"), (150, 40, "#fff"), (170, 56, "#2fae5f"), (200, 46, "#fff"), (30, 66, "#fff"), (210, 70, "#2fae5f"), (140, 66, "#2fae5f"), (100, 70, "#fff")]) + "</g>")
    b.append('<text x="4" y="128" font-size="6.5" font-weight="900" fill="#fff">MONTEVIDEO</text>')
    return svg("lib", "".join(b), ("#0c1730", "#26406a"))


# --------------------------------------------------------------------------- 10 Tbilisi
def tbilisi():
    b = []
    # parliament-like colonnade building
    b.append('<rect x="56" y="34" width="134" height="58" fill="#d9d2c0" stroke="#7a7262"/><rect x="50" y="28" width="146" height="8" fill="#cfc7b3" stroke="#7a7262"/>')
    b.append("".join(f'<rect x="{62+i*13}" y="40" width="6" height="52" fill="#efe9da" stroke="#a39a86" stroke-width=".5"/>' for i in range(10)))
    b.append('<path d="M118 18v10" stroke="#555"/><rect x="118" y="12" width="14" height="8" fill="#fff" stroke="#999" stroke-width=".4"/>'
             '<path d="M125 12v8M118 16h14" stroke="#d6262b" stroke-width="1.6"/>')
    b.append('<path d="M0 92h246v40H0z" fill="#2b2f3a"/>')
    # crowd with phone lights
    import random
    rnd = random.Random(28)
    heads = []
    for row, (y, s) in enumerate(((104, 1.6), (114, 1.9), (126, 2.3))):
        for i in range(30):
            x = i * 8.4 + (row % 2) * 4
            heads.append(f'<circle cx="{x:.1f}" cy="{y + rnd.uniform(-1.5, 1.5):.1f}" r="{s*1.9:.1f}" fill="{["#1c1f27","#2a2e38","#3a3528"][rnd.randint(0,2)]}"/>')
    b.append("".join(heads))
    b.append("".join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="#fff6b0"/>' for x, y in [(20, 98), (52, 96), (88, 99), (140, 97), (176, 95), (214, 99), (236, 96), (110, 94)]))
    # EU flags + Georgian flags on poles
    def eu(x, y):
        stars = "".join(f'<circle cx="{x+14+7*__import__("math").cos(a*0.5236):.1f}" cy="{y+9+6*__import__("math").sin(a*0.5236):.1f}" r=".9" fill="#ffd400"/>' for a in range(12))
        return f'<path d="M{x} {y}v40" stroke="#555" stroke-width="1.2"/><rect x="{x}" y="{y}" width="28" height="18" fill="#1d3f9c"/>{stars}'
    def ge(x, y):
        return (f'<path d="M{x} {y}v40" stroke="#555" stroke-width="1.2"/><rect x="{x}" y="{y}" width="26" height="17" fill="#fff"/>'
                f'<path d="M{x+13} {y}v17M{x} {y+8.5}h26" stroke="#d6262b" stroke-width="3"/>'
                f'<path d="M{x+6} {y+2}v5M{x+3.5} {y+4.5}h5M{x+20} {y+2}v5M{x+17.5} {y+4.5}h5M{x+6} {y+11}v5M{x+3.5} {y+13.5}h5M{x+20} {y+11}v5M{x+17.5} {y+13.5}h5" stroke="#d6262b" stroke-width="1.2"/>')
    b.append(eu(16, 62) + ge(66, 58) + eu(150, 56) + ge(196, 64) + eu(110, 70))
    b.append('<text x="242" y="128" text-anchor="end" font-size="6.5" font-weight="900" fill="#fff">TBILISI</text>')
    return svg("tb", "".join(b), ("#1b2440", "#5a5f80"))


# --------------------------------------------------------------------------- 11 Myanmar
def myanmar():
    b = ['<path d="M0 100h246v32H0z" fill="#9a8a5a"/>']
    b.append('<path d="M0 100c30-14 60-18 90-8 40-16 90-14 156 4v4H0z" fill="#6f8a4a"/>')
    # stilt houses
    def house(x, y, w=40):
        return (f'<path d="M{x} {y}h{w}v-18H{x}z" fill="#b58a52" stroke="#5a3e1a" stroke-width=".7"/>'
                f'<path d="M{x-4} {y-18}l{w/2+4} -14 {w/2+4} 14z" fill="#7a5a2a"/>'
                f'<path d="M{x+4} {y}v10M{x+w-4} {y}v10M{x+w/2} {y}v10" stroke="#5a3e1a" stroke-width="1.4"/>'
                f'<rect x="{x+w/2-5}" y="{y-12}" width="10" height="12" fill="#5a3e1a"/>')
    b.append(house(14, 92) + house(176, 90, 46))
    # wedding pavilion with garlands, struck
    b.append('<path d="M70 104V70h80v34" fill="#f1e2c4" stroke="#7a5a2a"/><path d="M64 70l46-20 46 20z" fill="#c0392b"/>')
    b.append('<path d="M72 74q8 6 16 0t16 0 16 0 16 0 12 0" fill="none" stroke="#e5c158" stroke-width="2"/>'
             '<g fill="#e94f8a">' + "".join(f'<circle cx="{76+i*8}" cy="77" r="1.8"/>' for i in range(9)) + "</g>")
    b.append(smoke(96, 54, 1.2, "#555", .8) + flame(104, 74, 1.0) + flame(122, 78, .8))
    # jet
    b.append('<g transform="translate(150,14)"><path d="M0 8l40-4 12 4-12 4z" fill="#3a3a3a"/><path d="M20 6l-10-10h5l14 10M20 10l-10 10h5l14-10" fill="#3a3a3a"/></g>')
    b.append('<path d="M150 26c-20 4-34 14-42 28" stroke="#888" stroke-width="1" stroke-dasharray="3 3" fill="none"/>')
    # people fleeing
    b.append(person(30, 126, 1.1, "#c0392b", "#333", "#a87850") + person(44, 126, 1.0, "#e5c158", "#333", "#c99a72")
             + person(196, 126, 1.1, "#2f5d8a", "#333", "#a87850", arm="up") + person(212, 126, .8, "#e94f8a", "#333", "#c99a72"))
    b.append('<text x="6" y="22" font-size="7" font-weight="900" fill="#fff">MOE BYE</text>')
    return svg("mm", "".join(b), ("#c97c4a", "#f1cfa0"))


# --------------------------------------------------------------------------- 12 Black Friday
def blackfriday():
    b = ['<path d="M0 108h246v24H0z" fill="#9aa1a8"/>']
    # store front
    b.append('<rect x="8" y="30" width="132" height="78" fill="#20232b"/><rect x="8" y="22" width="132" height="14" fill="#111"/>'
             '<text x="74" y="32.5" text-anchor="middle" font-size="9" font-weight="900" fill="#f4c96b">BLACK FRIDAY SALE</text>')
    b.append('<rect x="16" y="42" width="52" height="40" fill="#3c4a5c"/><rect x="80" y="42" width="52" height="40" fill="#3c4a5c"/>'
             '<text x="42" y="66" text-anchor="middle" font-size="13" font-weight="900" fill="#e94f4f">-50%</text>'
             '<text x="106" y="66" text-anchor="middle" font-size="13" font-weight="900" fill="#e94f4f">-40%</text>')
    # shoppers with bags
    def shopper(x, c, bag):
        return person(x, 128, 1.15, c, "#333", ["#e0b48c", "#a87850", "#c99a72"][int(x) % 3]) + \
            f'<rect x="{x+5}" y="112" width="7" height="8" fill="{bag}"/><path d="M{x+6} 112q2.5-3 5 0" stroke="#333" fill="none"/>'
    b.append(shopper(24, "#6b3fa0", "#e94f4f") + shopper(46, "#2f5d8a", "#f4c96b") + shopper(98, "#c0392b", "#2fae5f") + shopper(120, "#1f8a4c", "#e94f4f"))
    # giant phone with cart
    b.append('<rect x="160" y="10" width="62" height="98" rx="8" fill="#111"/><rect x="164" y="18" width="54" height="80" rx="3" fill="#f6f3ff"/>')
    b.append('<path d="M176 40h4l4 14h16l4-10h-22" fill="none" stroke="#6b3fa0" stroke-width="2" stroke-linejoin="round"/>'
             '<circle cx="186" cy="59" r="2" fill="#6b3fa0"/><circle cx="198" cy="59" r="2" fill="#6b3fa0"/>'
             '<text x="191" y="76" text-anchor="middle" font-size="11" font-weight="900" fill="#141414">$13.1bn</text>'
             '<text x="191" y="86" text-anchor="middle" font-size="6.5" font-weight="800" fill="#1f8a4c">ONLINE +11.1%</text>'
             '<rect x="170" y="89" width="42" height="6" rx="3" fill="#6b3fa0"/>')
    # delivery van with boxes
    b.append('<rect x="200" y="100" width="42" height="18" rx="2" fill="#f4f4f4" stroke="#555" stroke-width=".7"/><circle cx="208" cy="120" r="4" fill="#222"/><circle cx="234" cy="120" r="4" fill="#222"/>'
             '<rect x="146" y="112" width="12" height="10" fill="#c9a26a" stroke="#7a5a2a" stroke-width=".6"/><rect x="152" y="104" width="10" height="8" fill="#c9a26a" stroke="#7a5a2a" stroke-width=".6"/>')
    b.append('<text x="4" y="129" font-size="6.5" font-weight="900" fill="#fff">USA</text>')
    return svg("bf", "".join(b), ("#f0d9e6", "#fbf2f6"))


RICH.update({
    "libertadores": libertadores(),
    "tbilisi": tbilisi(),
    "myanmar": myanmar(),
    "blackfriday": blackfriday(),
})
