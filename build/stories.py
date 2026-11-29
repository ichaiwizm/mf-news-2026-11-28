"""The day's stories: Saturday 28 November 2026. Every item happened, or was first reported, that day.

Sources checked during research: AP, Reuters, AFP, BBC, Al Jazeera, The Guardian, ABC News (Australia), DW,
France 24, Times of Israel, Anadolu, Dhaka Tribune, Daily News Egypt, CNN/NBC/KTLA (USGS data), Adobe Analytics,
ESPN, Sky Sports, NASA, Wikipedia Current Events portal (28 Nov 2026).
"""

KICKER = "THE WORLD IN ONE DAY · WORLD NEWS SUMMARY"
MAST_LEFT = "DAILY WORLD BRIEF<br>Day 332 of 2026<br>ISO week 48"
MAST_RIGHT = "37 dated stories<br>6 regions &middot; 16 fields"
DATEBAR = (
    "<span>SATURDAY, 28 NOVEMBER 2026</span>"
    "<span>EVERY STORY HAPPENED OR WAS FIRST REPORTED ON 28.11.2026</span>"
    "<span>EUROPE &middot; MIDEAST &middot; AFRICA &middot; ASIA-PACIFIC &middot; AMERICAS</span>"
)
FOOTER = (
    "<span>Sources: AP &middot; Reuters &middot; AFP &middot; BBC &middot; Al Jazeera &middot; Guardian &middot; ABC Australia &middot; "
    "DW &middot; Times of Israel &middot; USGS &middot; Adobe &middot; ESPN &middot; NASA</span>"
    "<span>Date check: Sat 28 Nov 2026 = day 332, week 48</span>"
)

REGION_LABELS = {
    "Europe": "Europe",
    "Middle East": "Middle East",
    "Africa": "Africa",
    "Asia-Pacific": "Asia-Pacific",
    "Americas": "Americas",
    "World": "World & Science",
}

LAYOUT = {"toph": 318, "leadw": 404, "illh": 150, "maph": 262}

LEAD = {
    "n": 1,
    "region": "Asia-Pacific",
    "kicker": "No. 1 · LEAD · TAIWAN · LOCAL ELECTIONS",
    "head": "Taiwan votes: opposition KMT keeps 12 of 22 local governments",
    "body": (
        "<b>Taipei &mdash;</b> About 11,000 posts were filled across 22 cities and counties. The Kuomintang won "
        "12 councils and the ruling DPP 10, up on its last result; KMT mayor <b>Chiang Wan-an</b> is re-elected in Taipei. "
        "A test for President Lai before 2028."
    ),
    "lon": 121.5,
    "lat": 25.0,
    "off": (8, 8),
}

STORIES = [
    # ---------------- Europe
    {"n": 2, "region": "Europe", "icon": "missile", "lon": 31.9, "lat": 51.05, "off": (10, -9),
     "head": "Russia and Ukraine trade energy strikes.",
     "detail": "Russian drones kill at least 10 civilians, 7 in Nizhyn; Ukraine hits Novoshakhtinsk refinery."},
    {"n": 3, "region": "Europe", "icon": "energy", "lon": 30.5, "lat": 50.4, "off": (14, 2),
     "head": "Ukraine laser downs a jet drone, a first.",
     "detail": "“Blysk” system not yet ready for mass use, developer says."},
    {"n": 4, "region": "Europe", "icon": "protest", "lon": 19.8, "lat": 41.3, "off": (2, 10),
     "head": "Albania: thousands demand PM Rama quit.",
     "detail": "Independence Day rally in Tirana; tear gas, 30 hurt, 3 arrested."},
    {"n": 5, "region": "Europe", "icon": "religion", "lon": 12.45, "lat": 41.9, "off": (-8, 11),
     "head": "Pope Leo XIV urges dialogue.",
     "detail": "Addresses St Augustine conference at the Vatican."},
    {"n": 6, "region": "Europe", "icon": "football", "lon": -2.29, "lat": 53.46, "off": (-12, -14),
     "head": "Football upsets.",
     "detail": "Brentford win 4-0 at Man Utd; Alavés beat Real Madrid 2-1; 10-man Bayern 0-0 Hamburg; Inter 4-0 Genoa."},
    {"n": 7, "region": "Europe", "icon": "tennis", "lon": 11.34, "lat": 44.49, "off": (-4, -12),
     "head": "Spain beat GB 2-0 in Davis Cup semi.",
     "detail": "Alcaraz wins; final v hosts Italy in Bologna."},
    {"n": 8, "region": "Europe", "icon": "rugby", "lon": -0.34, "lat": 51.46, "off": (-20, -1),
     "head": "New Zealand beat England 26-8",
     "detail": "at Twickenham."},
    # ---------------- Africa
    {"n": 9, "region": "Africa", "icon": "virus", "lon": 23.6, "lat": -3.0,
     "head": "DR Congo Ebola deaths pass 6,000.",
     "detail": "12,254 confirmed cases, health ministry data show."},
    {"n": 10, "region": "Africa", "icon": "election", "lon": 3.06, "lat": 36.75, "off": (-8, 5),
     "head": "Algeria local elections:", "detail": "24m voters; 21.9% turnout by 4pm."},
    {"n": 11, "region": "Africa", "icon": "election", "lon": 7.5, "lat": 9.06,
     "head": "Nigeria tests 2027 voting kit", "detail": "in all 8,838 wards."},
    {"n": 12, "region": "Africa", "icon": "death", "lon": 27.5, "lat": -32.0,
     "head": "S. Africa: state funeral", "detail": "for ex-deputy president Mlambo-Ngcuka, 71."},
    {"n": 13, "region": "Africa", "icon": "politics", "lon": 31.6, "lat": 4.85,
     "head": "South Sudan extends voter sign-up",
     "detail": "to 5 Dec; ~1.3m registered."},
    # ---------------- Middle East
    {"n": 14, "region": "Middle East", "icon": "conflict", "lon": 34.45, "lat": 31.5, "off": (-12, 4),
     "head": "Gaza: strike kills two MSF clinic guards.",
     "detail": "MSF says they were staff; Israel says Hamas members."},
    {"n": 15, "region": "Middle East", "icon": "people", "lon": 35.2, "lat": 31.9, "off": (-9, -9),
     "head": "West Bank settlers wound 6",
     "detail": "and seize 3 homes near Ramallah."},
    {"n": 16, "region": "Middle East", "icon": "politics", "lon": 35.2, "lat": 31.77, "off": (4, -14),
     "head": "Israel: Netanyahu offers Eisenkot rotation",
     "detail": "as premier; Eisenkot holds the mandate to form a government."},
    {"n": 17, "region": "Middle East", "icon": "election", "lon": 35.3, "lat": 31.7, "off": (-2, 12),
     "head": "8 nations urge Palestinian polls by March 2027.",
     "detail": "UK, France, Canada, Australia and 4 others press the PA."},
    {"n": 18, "region": "Middle East", "icon": "oil", "lon": 56.3, "lat": 26.6, "off": (9, 4),
     "head": "Iran's IRGC says 2 tankers hit mines",
     "detail": "near Hormuz; not independently confirmed."},
    {"n": 19, "region": "Middle East", "icon": "diplomacy", "lon": 47.98, "lat": 29.37, "off": (-2, -11),
     "head": "Iran denies Kuwait drone strike",
     "detail": "that killed two Italian technicians."},
    {"n": 20, "region": "Middle East", "icon": "ship", "lon": 48.2, "lat": 13.98, "off": (-6, 6),
     "head": "Somali gunmen hijack ship off Yemen.",
     "detail": "Panama-flagged Marsa Virgo seized near Balhaf."},
    {"n": 21, "region": "Middle East", "icon": "racing", "lon": 51.45, "lat": 25.49, "off": (6, 10),
     "head": "F1 Qatar: Russell on pole,",
     "detail": "Antonelli 2nd; Mercedes front-row lockout."},
    # ---------------- Asia-Pacific
    {"n": 22, "region": "Asia-Pacific", "icon": "election", "lon": 144.96, "lat": -37.8,
     "head": "Australia: Labor ousted in Victoria",
     "detail": "after 12 years; Liberal Jess Wilson to be premier."},
    {"n": 23, "region": "Asia-Pacific", "icon": "plane", "lon": 97.0, "lat": 20.5, "off": (-2, -9),
     "head": "Myanmar junta airstrikes kill 60+", "detail": "over 3 days."},
    {"n": 24, "region": "Asia-Pacific", "icon": "accident", "lon": 71.15, "lat": 34.87,
     "head": "Afghan depot blast kills 10 students,", "detail": "110 hurt."},
    {"n": 25, "region": "Asia-Pacific", "icon": "protest", "lon": 91.18, "lat": 23.46, "off": (-6, 8),
     "head": "Bangladesh: Awami League, BNP clash;",
     "detail": "police fire tear gas, homes of ex-MPs burned."},
    # ---------------- Americas
    {"n": 27, "region": "Americas", "icon": "quake", "lon": -118.4, "lat": 33.9, "off": (-12, 4),
     "head": "M5.0 quake off Los Angeles,",
     "detail": "~100 aftershocks; LAX windows break; no major injuries."},
    {"n": 28, "region": "Americas", "icon": "shopping", "lon": -74.0, "lat": 40.7, "off": (15, -2),
     "head": "Record US Black Friday:",
     "detail": "$13.1bn spent online, up 11.1% (Adobe)."},
    {"n": 29, "region": "Americas", "icon": "money", "lon": -87.57, "lat": 37.97, "off": (-6, -12),
     "head": "Indiana's United Fidelity Bank shut,",
     "detail": "$5.9bn assets: largest US bank failure since 2024."},
    {"n": 30, "region": "Americas", "icon": "accident", "lon": -87.64, "lat": 14.53, "off": (-10, 4),
     "head": "Honduras bus crash kills 9,", "detail": "injures 28."},
    {"n": 31, "region": "Americas", "icon": "flood", "lon": -79.9, "lat": -2.2, "off": (-10, 0),
     "head": "El Niño floods hit Ecuador, Peru;", "detail": "34 dead in Ecuador."},
    {"n": 32, "region": "Americas", "icon": "law", "lon": -59.5, "lat": -51.7, "off": (12, -14),
     "head": "Falklands oil: ITLOS rejects Argentina,",
     "detail": "18-3 vote lets UK-licensed Sea Lion project go on."},
    {"n": 33, "region": "Americas", "icon": "trophy", "lon": -46.6, "lat": -23.5, "off": (8, 4),
     "head": "Palmeiras win 4th Copa Libertadores,",
     "detail": "1-0 v Estudiantes."},
    {"n": 34, "region": "Americas", "icon": "football", "lon": -87.55, "lat": 33.2, "off": (-4, 10),
     "head": "Auburn stun No. 6 Alabama 30-23",
     "detail": "in the Iron Bowl."},
    {"n": 35, "region": "Americas", "icon": "music", "lon": -118.78, "lat": 34.03, "off": (-9, -9),
     "head": "Beach Boys co-founder Mike Love dies at 85."},
    {"n": 36, "region": "Americas", "icon": "snow", "lon": -72.8, "lat": 43.6, "off": (2, -16),
     "head": "Skiing: NZ's Robinson beats Shiffrin",
     "detail": "by 0.11s in Killington giant slalom."},
    # ---------------- World & science
    {"n": 38, "region": "World", "icon": "people", "lon": 6.14, "lat": 46.2, "off": (-24, 9),
     "head": "UNHCR seeks $7.1bn for 2027;",
     "detail": "117.8m people forcibly displaced."},
    {"n": 39, "region": "World", "icon": "space", "lon": -80.6, "lat": 28.4, "off": (8, 6),
     "head": "Cygnus NG-25 cargo craft at the pad",
     "detail": "for Sunday's ISS launch with ~5 t of supplies (NASA)."},
]

COLUMNS = [["Europe", "World"], ["Middle East"], ["Asia-Pacific", "Africa"], ["Americas"]]

# number the stories in reading order (lead = 1, then column by column)
_order = [r for c in COLUMNS for r in c]
STORIES.sort(key=lambda st: (_order.index(st["region"]), st["n"]))
for _i, _st in enumerate(STORIES):
    _st["n"] = _i + 2

NUMBERS = [
    ("M5.0", "quake off Los Angeles"),
    ("6,025", "Ebola deaths in DR Congo"),
    ("$13.1bn", "US Black Friday online sales"),
    ("12 v 10", "KMT v DPP, Taiwan"),
    ("60+", "killed by Myanmar airstrikes"),
    ("18–3", "ITLOS vote on Falklands oil"),
]

MAP_EXTRA = ""

LEAD_SVG = """<svg viewBox="0 0 404 150" width="404" height="150" xmlns="http://www.w3.org/2000/svg">
<rect width="404" height="150" fill="#f3efe6"/>
<circle cx="70" cy="40" r="18" fill="#f4c96b"/>
<g fill="#b9c3cc">
 <rect x="0" y="96" width="22" height="40"/><rect x="24" y="84" width="18" height="52"/><rect x="44" y="104" width="26" height="32"/>
 <rect x="120" y="92" width="20" height="44"/><rect x="142" y="102" width="24" height="34"/>
</g>
<g fill="#5d7183">
 <path d="M90 136 V60 h6 v-8 h-4 l8-30 8 30 h-4 v8 h6 v76z"/>
 <path d="M86 70h28l-3 6h-22zM86 82h28l-3 6h-22zM86 94h28l-3 6h-22zM86 106h28l-3 6h-22zM86 118h28l-3 6h-22z" fill="#7d90a2"/>
 <rect x="99" y="8" width="2" height="16"/>
</g>
<text x="100" y="146" text-anchor="middle" font-family="Inter" font-size="9" font-weight="700" fill="#333">TAIPEI</text>
<rect x="0" y="136" width="200" height="2" fill="#5d7183"/>
<g transform="translate(176,52)">
 <rect x="0" y="34" width="62" height="48" rx="3" fill="#fff" stroke="#222" stroke-width="2.2"/>
 <rect x="14" y="40" width="34" height="5" rx="2" fill="#222"/>
 <text x="31" y="68" text-anchor="middle" font-family="Inter" font-weight="900" font-size="12" fill="#222">VOTE</text>
 <g transform="rotate(-8 31 20)"><rect x="18" y="4" width="26" height="34" fill="#fff" stroke="#222" stroke-width="1.6"/>
 <path d="M23 14l4 4 8-9" fill="none" stroke="#b3202e" stroke-width="2.4"/><path d="M23 26h16M23 31h12" stroke="#999" stroke-width="1.4"/></g>
 <path d="M44 0c6 2 10 6 10 12l-4 14c-1 3-5 3-6 0l-2-8" fill="#e2b48c" stroke="#222" stroke-width="1.6"/>
</g>
<g transform="translate(256,8)" font-family="Inter">
 <text x="0" y="10" font-size="11" font-weight="800" fill="#222">22 LOCAL GOV'TS</text>
 <g id="blue">
  <rect x="0" y="18" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="23" y="18" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="46" y="18" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="69" y="18" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="92" y="18" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="115" y="18" width="20" height="20" rx="3" fill="#1d4fa0"/>
  <rect x="0" y="41" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="23" y="41" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="46" y="41" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="69" y="41" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="92" y="41" width="20" height="20" rx="3" fill="#1d4fa0"/><rect x="115" y="41" width="20" height="20" rx="3" fill="#1d4fa0"/>
 </g>
 <g>
  <rect x="0" y="72" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="23" y="72" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="46" y="72" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="69" y="72" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="92" y="72" width="20" height="20" rx="3" fill="#1f8a4c"/>
  <rect x="0" y="95" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="23" y="95" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="46" y="95" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="69" y="95" width="20" height="20" rx="3" fill="#1f8a4c"/><rect x="92" y="95" width="20" height="20" rx="3" fill="#1f8a4c"/>
 </g>
 <text x="0" y="130" font-size="12" font-weight="900" fill="#1d4fa0">KMT 12</text>
 <text x="62" y="130" font-size="12" font-weight="900" fill="#1f8a4c">DPP 10</text>
</g>
</svg>"""


QUAKE_SCENE = """<div class="scene"><svg viewBox="0 0 246 92" width="100%" height="92" xmlns="http://www.w3.org/2000/svg" font-family="Inter">
<rect width="246" height="92" fill="#f6f3ec"/>
<g transform="translate(6,8)">
 <rect x="0" y="0" width="112" height="76" rx="4" fill="#fff" stroke="#333" stroke-width="1.4"/>
 <path d="M4 44h14l4-6 4 10 5-26 6 40 5-34 5 22 4-12 4 8 6-4h47" fill="none" stroke="#b3202e" stroke-width="1.8" stroke-linejoin="round"/>
 <text x="8" y="16" font-size="15" font-weight="900" fill="#141414">M5.0</text>
 <text x="104" y="16" text-anchor="end" font-size="9" font-weight="700" fill="#555">USGS</text>
 <text x="8" y="70" font-size="9" font-weight="700" fill="#333">~100 aftershocks</text>
</g>
<g transform="translate(128,8)">
 <path d="M0 76h112" stroke="#333" stroke-width="1.4"/>
 <path d="M6 76V40h20v36M30 76V22h22v54M56 76V46h14v30M74 76V30h18v46M96 76V50h12v26" fill="#dfe5ea" stroke="#333" stroke-width="1.2"/>
 <path d="M34 28h5v5h-5zM43 28h5v5h-5zM34 38h5v5h-5zM43 38h5v5h-5zM78 36h4v4h-4zM85 36h4v4h-4zM78 46h4v4h-4z" fill="#8aa4b8"/>
 <path d="M40 54l3 4-2 4 4 4-2 4" fill="none" stroke="#b3202e" stroke-width="1.4"/>
 <path d="M2 14c3-3 5 3 8 0M98 10c3-3 5 3 8 0M14 4c3-3 5 3 8 0" fill="none" stroke="#b3202e" stroke-width="1.2"/>
 <text x="56" y="10" text-anchor="middle" font-size="9" font-weight="800" fill="#333">LOS ANGELES</text>
</g></svg><div class="cap">No. 28 &middot; M5.0 QUAKE SHAKES L.A.</div></div>"""

SHOP_SCENE = """<div class="scene"><svg viewBox="0 0 246 54" width="100%" height="48" xmlns="http://www.w3.org/2000/svg" font-family="Inter">
<rect width="246" height="54" fill="#f6f3ec"/>
<g transform="translate(8,4) scale(.92)">
 <rect x="0" y="0" width="70" height="44" rx="3" fill="#fff" stroke="#333" stroke-width="1.4"/>
 <path d="M-6 48h82" stroke="#333" stroke-width="2"/>
 <path d="M20 14h4l4 14h16l4-10H26" fill="none" stroke="#6b3fa0" stroke-width="1.8" stroke-linejoin="round"/>
 <circle cx="30" cy="33" r="2.2" fill="#6b3fa0"/><circle cx="42" cy="33" r="2.2" fill="#6b3fa0"/>
</g>
<text x="90" y="20" font-size="20" font-weight="900" font-family="Noto Serif Display" fill="#141414">$13.1bn</text>
<text x="90" y="35" font-size="10" font-weight="700" fill="#333">US online Black Friday, +11.1%</text>
<text x="90" y="48" font-size="10" font-weight="700" fill="#333">a record (Adobe) &#183; No. 29</text>
</svg></div>"""

SCORE_SCENE = """<div class="scene"><svg viewBox="0 0 246 56" width="100%" height="56" xmlns="http://www.w3.org/2000/svg" font-family="Inter">
<rect width="246" height="56" fill="#1d3b2a"/>
<path d="M0 46h246" stroke="#fff" stroke-opacity=".5"/><circle cx="123" cy="46" r="12" fill="none" stroke="#fff" stroke-opacity=".5"/>
<rect x="34" y="6" width="178" height="30" rx="3" fill="#111" stroke="#f4c96b" stroke-width="1.2"/>
<text x="100" y="26" text-anchor="end" font-size="12" font-weight="800" fill="#fff">MAN UTD</text>
<text x="123" y="27" text-anchor="middle" font-size="15" font-weight="900" fill="#f4c96b">0-4</text>
<text x="146" y="26" font-size="12" font-weight="800" fill="#fff">BRENTFORD</text>
<text x="123" y="53" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">OLD TRAFFORD &#183; FIRST WIN THERE SINCE 1937 &#183; No. 6</text>
</svg></div>"""

EXTRAS = {1: QUAKE_SCENE, 2: SCORE_SCENE, 3: SHOP_SCENE}
