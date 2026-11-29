"""Small drawn news scenes (120x66 viewBox) for the scene strip of the 28 Nov 2026 broadsheet."""

SKY = "#eef3f7"
INK = "#1d1d1d"


def wrap(body, bg=SKY):
    return (
        f'<svg viewBox="0 0 120 66" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg" font-family="Inter">'
        f'<rect width="120" height="66" fill="{bg}"/>{body}</svg>'
    )


SCENES = {
    # Russian drone over Ukrainian town / Ukrainian strike on refinery: drone + burning refinery
    "ukraine": wrap(
        '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
        '<path d="M8 58V36h18v22M30 58V28h20v22M54 58V40h14v18" fill="#cfd6dc" stroke="#333" stroke-width=".8"/>'
        '<path d="M74 58V34h8l3 6 4-4 3 8 4-2v16z" fill="#b9b2a6" stroke="#333" stroke-width=".8"/>'
        '<path d="M100 58V38h14v20" fill="#cfd6dc" stroke="#333" stroke-width=".8"/>'
        '<path d="M80 34c-4-8 2-12 6-10 2-8 12-8 14-2 6-2 10 4 6 8" fill="#8a8a8a" opacity=".55"/>'
        '<path d="M84 40c-1-4 2-6 3-9 2 3 3 6 2 9z" fill="#e8742c"/>'
        '<path d="M12 40h4v4h-4zM19 40h4v4h-4zM34 32h4v4h-4zM42 32h4v4h-4zM34 40h4v4h-4zM42 40h4v4h-4z" fill="#8aa4b8"/>'
        '<g transform="translate(40,6)"><path d="M0 8l14-3 14 3-14 3z" fill="#333"/><path d="M12 2h4v12h-4z" fill="#333"/></g>'
        '<path d="M66 18l14 14" stroke="#b3202e" stroke-width="1.2" stroke-dasharray="2 2"/>'
        '<text x="4" y="64.5" font-size="6" font-weight="800" fill="#333">NIZHYN, CHERNIHIV REGION</text>'
    ),
    # Gaza clinic struck
    "gaza": wrap(
        '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
        '<rect x="30" y="26" width="60" height="32" fill="#f2efe8" stroke="#333" stroke-width="1"/>'
        '<rect x="52" y="40" width="14" height="18" fill="#7b6f5e"/>'
        '<rect x="36" y="32" width="10" height="8" fill="#9fb3c2"/><rect x="74" y="32" width="10" height="8" fill="#9fb3c2"/>'
        '<rect x="54" y="12" width="12" height="12" fill="#fff" stroke="#b3202e"/><path d="M60 14v8M56 18h8" stroke="#b3202e" stroke-width="2.4"/>'
        '<path d="M86 26l6-8 4 6 6-6" fill="none" stroke="#666" stroke-width="1"/>'
        '<path d="M92 4c8 2 10 8 8 14" stroke="#555" stroke-width="3" fill="none" opacity=".45"/>'
        '<text x="60" y="65" text-anchor="middle" font-size="6" font-weight="700" fill="#333">GAZA CITY CLINIC</text>'
    ),
    # tanker in Strait of Hormuz with sea mine
    "hormuz": wrap(
        '<rect y="40" width="120" height="26" fill="#bcd3e3"/>'
        '<path d="M14 40l6 10h62l8-10z" fill="#5b3d2e" stroke="#222" stroke-width=".8"/>'
        '<rect x="66" y="30" width="12" height="10" fill="#e9e4da" stroke="#222" stroke-width=".8"/><rect x="70" y="24" width="3" height="6" fill="#222"/>'
        '<path d="M22 40h40" stroke="#c9a25f" stroke-width="2"/>'
        '<circle cx="98" cy="54" r="5" fill="#333"/><path d="M98 47v-3M98 61v3M91 54h-3M105 54h3M93 49l-2-2M103 49l2-2" stroke="#333" stroke-width="1.4"/>'
        '<path d="M2 47c4-2 6 2 10 0s6 2 10 0" fill="none" stroke="#fff" stroke-width=".8"/>'
        '<text x="4" y="12" font-size="7" font-weight="800" fill="#c2571a">IRGC CLAIM</text>'
        '<text x="4" y="21" font-size="6" font-weight="700" fill="#333">STRAIT OF HORMUZ</text>'
    ),
    # Victoria election: ballot + Melbourne skyline
    "victoria": wrap(
        '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
        '<path d="M60 58V30h8v28M70 58V20h9v38M81 58V34h8v24M91 58V26h7v32M100 58V40h12v18" fill="#c7d2dc" stroke="#333" stroke-width=".7"/>'
        '<path d="M74 20l0-8" stroke="#333" stroke-width="1"/>'
        '<rect x="10" y="30" width="34" height="28" rx="2" fill="#fff" stroke="#222" stroke-width="1.3"/>'
        '<rect x="18" y="33" width="18" height="3" fill="#222"/>'
        '<g transform="rotate(-10 27 20)"><rect x="18" y="10" width="17" height="22" fill="#fff" stroke="#222"/><path d="M21 18l3 3 6-6" stroke="#1d4fa0" stroke-width="2" fill="none"/></g>'
        '<text x="27" y="52" text-anchor="middle" font-size="6.5" font-weight="900" fill="#1d4fa0">VIC</text>'
        '<text x="86" y="65" text-anchor="middle" font-size="6" font-weight="700" fill="#333">MELBOURNE</text>'
    ),
    # Ebola: virus particles + health worker
    "ebola": wrap(
        '<path d="M8 46c6-12 18-22 34-24" fill="none" stroke="#2c8a3e" stroke-width="3" stroke-linecap="round"/>'
        '<path d="M42 22c6-1 9 4 6 8s-9 2-8-3" fill="none" stroke="#2c8a3e" stroke-width="3" stroke-linecap="round"/>'
        '<path d="M14 54c8-4 16-2 22 4" fill="none" stroke="#2c8a3e" stroke-width="3" stroke-linecap="round"/>'
        '<g transform="translate(78,10)"><circle cx="12" cy="9" r="8" fill="#f4f4f4" stroke="#222"/>'
        '<rect x="5" y="6" width="14" height="5" rx="2" fill="#9fc6e0" stroke="#222" stroke-width=".7"/>'
        '<path d="M0 50V26c0-6 5-9 12-9s12 3 12 9v24z" fill="#f4f4f4" stroke="#222"/>'
        '<path d="M8 30h8M12 26v8" stroke="#b3202e" stroke-width="2"/></g>'
        '<text x="4" y="12" font-size="7" font-weight="800" fill="#2c8a3e">6,025 DEATHS</text>'
    ),
    # LA quake
    "quake": wrap(
        '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
        '<path d="M62 58V32h12v26M76 58V22h12v36M90 58V36h10v22M102 58V28h12v30" fill="#dfe5ea" stroke="#333" stroke-width=".8"/>'
        '<path d="M80 40l2 4-2 4 3 4-2 6" fill="none" stroke="#b3202e" stroke-width="1.2"/>'
        '<path d="M58 22c2-2 4 2 6 0M106 16c2-2 4 2 6 0" fill="none" stroke="#b3202e" stroke-width="1"/>'
        '<path d="M2 40h8l3-6 3 10 3-22 4 30 3-24 3 16 3-8 3 4h17" fill="none" stroke="#b3202e" stroke-width="1.4" stroke-linejoin="round"/>'
        '<text x="4" y="14" font-size="11" font-weight="900" fill="#141414">M5.0</text>'
    ),
    # Palmeiras Libertadores trophy
    "trophy": wrap(
        '<path d="M44 10h32v14c0 10-7 16-16 16s-16-6-16-16z" fill="#e5c158" stroke="#7a5d12" stroke-width="1"/>'
        '<path d="M44 14h-8c0 8 4 12 10 12M76 14h8c0 8-4 12-10 12" fill="none" stroke="#7a5d12" stroke-width="1.4"/>'
        '<path d="M56 40h8v8h-8zM48 48h24v6H48z" fill="#5a4a1a"/>'
        '<path d="M0 58h120v8H0z" fill="#1f6b3a"/>'
        '<text x="60" y="64.5" text-anchor="middle" font-size="6" font-weight="800" fill="#fff">PALMEIRAS 1-0 ESTUDIANTES</text>'
    ),
    # Mike Love: surfboard + microphone + notes
    "music": wrap(
        '<path d="M0 50c10-4 20 4 30 0s20 4 30 0 20 4 30 0 20 4 30 0v16H0z" fill="#9cc8e0"/>'
        '<ellipse cx="34" cy="30" rx="6" ry="24" transform="rotate(20 34 30)" fill="#f4c96b" stroke="#7a5d12"/>'
        '<path d="M30 8l8 44" stroke="#c2571a" stroke-width="1.4" transform="rotate(0)"/>'
        '<circle cx="80" cy="18" r="7" fill="#444"/><path d="M80 25v20M72 46h16" stroke="#444" stroke-width="2.4"/>'
        '<path d="M98 10v12M98 10l8-2v12" stroke="#222" stroke-width="1.4" fill="none"/><circle cx="96" cy="22" r="2.4" fill="#222"/><circle cx="104" cy="20" r="2.4" fill="#222"/>'
        '<text x="110" y="64" text-anchor="end" font-size="6" font-weight="800" fill="#1d1d1d">1941&#8211;2026</text>'
    ),
    # Albania protest water cannon
    "protest": wrap(
        '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
        '<g fill="#555">' + "".join(
            f'<circle cx="{x}" cy="40" r="3.4"/><path d="M{x-4} 58v-12c0-3 2-4 4-4s4 1 4 4v12z"/>' for x in (8, 18, 28, 38, 48)
        ) + '</g>'
        '<rect x="14" y="20" width="22" height="12" fill="#fff" stroke="#222"/><path d="M25 32v8" stroke="#222"/>'
        '<text x="25" y="29" text-anchor="middle" font-size="6.5" font-weight="900" fill="#b3202e">RAMA</text>'
        '<path d="M84 58V42h30v16z" fill="#4d5a66"/><path d="M90 42v-6h8v6" fill="#4d5a66"/><circle cx="90" cy="58" r="3" fill="#222"/><circle cx="108" cy="58" r="3" fill="#222"/>'
        '<path d="M92 36C80 28 66 30 56 38" fill="none" stroke="#6fa8d6" stroke-width="3" stroke-linecap="round"/>'
        '<path d="M62 20c3-3 6-1 8 2" fill="none" stroke="#aaa" stroke-width="2"/>'
        '<text x="84" y="14" font-size="6" font-weight="700" fill="#333">TIRANA</text>'
    ),
    # Myanmar airstrikes: jet + smoke over village
    "airstrike": wrap(
        '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
        '<path d="M20 14l30-4 10 4-10 4z" fill="#555"/><path d="M34 12l-8-8h4l12 8M34 16l-8 8h4l12-8" fill="#555"/>'
        '<path d="M70 58l8-10 8 10zM88 58l7-9 7 9z" fill="#b8a07a" stroke="#333" stroke-width=".7"/>'
        '<path d="M60 56c-6-8 0-14 6-12 0-8 10-10 14-4 6-4 14 2 10 10" fill="#999" opacity=".7"/>'
        '<path d="M66 52c-2-4 2-8 5-6" fill="none" stroke="#e8742c" stroke-width="2"/>'
        '<text x="4" y="64" font-size="6" font-weight="700" fill="#333">SHAN STATE</text>'
    ),
    # Black Friday cart + laptop
    "shopping": wrap(
        '<rect x="10" y="12" width="56" height="36" rx="2" fill="#fff" stroke="#222" stroke-width="1.2"/>'
        '<path d="M4 52h68" stroke="#222" stroke-width="2.4"/>'
        '<path d="M24 22h4l4 14h16l4-10H30" fill="none" stroke="#6b3fa0" stroke-width="1.8" stroke-linejoin="round"/>'
        '<circle cx="34" cy="41" r="2" fill="#6b3fa0"/><circle cx="46" cy="41" r="2" fill="#6b3fa0"/>'
        '<text x="74" y="28" font-size="10" font-weight="900" fill="#141414">$13.1</text>'
        '<text x="74" y="38" font-size="8" font-weight="800" fill="#141414">billion</text>'
        '<text x="74" y="48" font-size="7" font-weight="800" fill="#2c8a3e">+11.1%</text>'
    ),
    # Old Trafford scoreboard
    "score": wrap(
        '<path d="M0 50h120" stroke="#fff" stroke-opacity=".5"/><circle cx="60" cy="50" r="10" fill="none" stroke="#fff" stroke-opacity=".5"/>'
        '<rect x="6" y="10" width="108" height="28" rx="3" fill="#111" stroke="#f4c96b"/>'
        '<text x="44" y="29" text-anchor="end" font-size="7" font-weight="800" fill="#fff">MAN UTD</text>'
        '<text x="60" y="30" text-anchor="middle" font-size="13" font-weight="900" fill="#f4c96b">0-4</text>'
        '<text x="76" y="29" font-size="7" font-weight="800" fill="#fff">BRENTFORD</text>'
        '<text x="60" y="62" text-anchor="middle" font-size="6" font-weight="700" fill="#fff">1st win there since 1937</text>',
        bg="#1d5a36",
    ),
    # Cygnus / Falcon 9 on pad
    "rocket": wrap(
        '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
        '<path d="M56 58V18c0-6 2-10 4-12 2 2 4 6 4 12v40z" fill="#f4f4f4" stroke="#222"/>'
        '<path d="M56 46l-6 12h6M64 46l6 12h-6" fill="#333"/>'
        '<path d="M70 58V12h3v46M70 20h-6M70 34h-6" stroke="#b3202e" stroke-width="1.4" fill="none"/>'
        '<text x="4" y="12" font-size="7" font-weight="800" fill="#333">CAPE</text><text x="4" y="21" font-size="7" font-weight="800" fill="#333">CANAVERAL</text><text x="80" y="40" font-size="7" font-weight="800" fill="#333">NG-25</text>'
    ),
    # Davis Cup tennis
    "tennis": wrap(
        '<rect x="0" y="34" width="120" height="32" fill="#c46a3a"/><path d="M10 64l10-30h80l10 30" fill="none" stroke="#fff"/>'
        '<path d="M14 46h92" stroke="#fff" stroke-width="2"/><path d="M14 46v-6M106 46v-6" stroke="#fff"/>'
        '<circle cx="74" cy="16" r="5" fill="#d9e84a" stroke="#888"/><path d="M71 14c2 2 4 2 6 0" stroke="#fff" fill="none"/>'
        '<text x="4" y="12" font-size="7" font-weight="800" fill="#b3202e">ESP 2-0 GBR</text>'
    ),
}

SCENES["riyadh"] = wrap(
    '<path d="M0 58h120" stroke="#555" stroke-width="1.2"/>'
    '<path d="M70 58V20c0-6 3-10 7-12 4 2 7 6 7 12v38z" fill="#c7d2dc" stroke="#333" stroke-width=".8"/>'
    '<path d="M74 14h6" stroke="#eaf2f8" stroke-width="5"/>'
    '<path d="M50 58V38h14v20M90 58V32h10v26M102 58V42h14v16M30 58V46h16v12" fill="#dfe5ea" stroke="#333" stroke-width=".7"/>'
    '<path d="M6 8l26 16" stroke="#555" stroke-width="2.6" stroke-linecap="round"/>'
    '<path d="M2 5l6 4" stroke="#e8742c" stroke-width="2"/>'
    '<path d="M60 52l-18-26" stroke="#888" stroke-width="1" stroke-dasharray="2 2"/>'
    '<circle cx="36" cy="26" r="7" fill="#f4c96b"/><circle cx="36" cy="26" r="4" fill="#e8742c"/>'
    '<path d="M36 15v-4M36 37v4M25 26h-4M47 26h4M28 18l-3-3M44 34l3 3M44 18l3-3M28 34l-3 3" stroke="#e8742c" stroke-width="1.2"/>'
    '<text x="116" y="12" text-anchor="end" font-size="7" font-weight="800" fill="#d0611a">INTERCEPTED</text>'
    '<text x="60" y="65" text-anchor="middle" font-size="6" font-weight="700" fill="#333">RIYADH</text>'
)

SCENES["crete"] = wrap(
    '<rect y="36" width="120" height="30" fill="#8fbfdc"/>'
    '<path d="M70 36c6-10 14-14 24-12 8 2 14 6 26 6v6z" fill="#c9b98e" stroke="#7a6a4a" stroke-width=".8"/>'
    '<path d="M12 44l4 8h40l6-8z" fill="#7b5a3a" stroke="#222" stroke-width=".8"/>'
    + "".join(f'<circle cx="{x}" cy="39" r="2.6" fill="#333"/><path d="M{x-2.5} 44v-2c0-1.5 1-2 2.5-2s2.5.5 2.5 2v2z" fill="#e8742c"/>' for x in (20, 27, 34, 41, 48, 55))
    + '<path d="M4 58c4-2 6 2 10 0s6 2 10 0M64 60c4-2 6 2 10 0s6 2 10 0" fill="none" stroke="#fff" stroke-width=".8"/>'
    '<text x="96" y="20" text-anchor="middle" font-size="7" font-weight="800" fill="#333">CRETE</text>'
    '<text x="4" y="12" font-size="7" font-weight="800" fill="#1f5fa8">1,100+ IN 2 DAYS</text>'
)

SCENES["taiwan"] = wrap(
    '<path d="M0 60h120" stroke="#555" stroke-width="1.2"/>'
    '<rect x="2" y="44" width="9" height="16" fill="#c7d2dc"/><rect x="34" y="48" width="10" height="12" fill="#c7d2dc"/>'
    '<path d="M16 60V24h3v-4h-2l4-14 4 14h-2v4h3v36z" fill="#5d7183"/>'
    '<path d="M14 30h14l-1 3H15zM14 37h14l-1 3H15zM14 44h14l-1 3H15zM14 51h14l-1 3H15z" fill="#7d90a2"/>'
    '<g transform="translate(46,30)"><rect x="0" y="12" width="22" height="18" rx="1.5" fill="#fff" stroke="#222" stroke-width="1.2"/>'
    '<rect x="5" y="15" width="12" height="2.4" fill="#222"/>'
    '<g transform="rotate(-8 11 6)"><rect x="5" y="-2" width="11" height="14" fill="#fff" stroke="#222" stroke-width=".9"/>'
    '<path d="M7 4l2 2 4-4" fill="none" stroke="#b3202e" stroke-width="1.4"/></g></g>'
    + "".join(
        f'<rect x="{74 + (i % 6) * 7.4:.1f}" y="{14 + (i // 6) * 7.4:.1f}" width="6.2" height="6.2" rx="1" '
        f'fill="{"#1d4fa0" if i < 11 else ("#1f8a4c" if i < 21 else "#888")}"/>'
        for i in range(22)
    )
    + '<text x="74" y="51" font-size="6.4" font-weight="900" fill="#1d4fa0">KMT 11</text>'
    '<text x="98" y="51" font-size="6.4" font-weight="900" fill="#1f8a4c">DPP 10</text>'
    '<text x="74" y="9" font-size="6" font-weight="800" fill="#333">22 CHIEFS</text>'
)
