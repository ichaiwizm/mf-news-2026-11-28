"""The day's stories: Saturday 28 November 2026. Every item happened, or was first reported, that day.

Each item was re-checked on 29 Nov 2026 against reports dated 28 Nov (AP, Reuters, AFP, BBC, Al Jazeera, Guardian,
ABC Australia, Focus Taiwan, France 24, Euronews, CNN, Times of Israel, Anadolu, Daily Star, Dawn/India TV, Korea Herald,
Xinhua, Irrawaddy, Bernama, Tengrinews, Radio Tamazuj, APS, Kyiv Independent, Adobe, USGS/KTLA, ESPN, NBC, F1, NASA).
Items first reported earlier (Ukraine laser, UNHCR appeal, IRGC tanker mines, Indiana bank closure) were dropped.
"""

KICKER = "THE WORLD IN ONE DAY · WORLD NEWS SUMMARY"
MAST_LEFT = "DAILY WORLD BRIEF<br>Day 332 of 2026<br>ISO week 48"
MAST_RIGHT = "{count} dated, sourced stories<br>11 regions &middot; 20 fields<br>10 drawn scenes &middot; map"
DATEBAR = (
    "<span>SATURDAY, 28 NOVEMBER 2026</span>"
    "<span>DATE CHECK: EVERY STORY HAPPENED OR WAS FIRST REPORTED ON 28.11.2026</span>"
    "<span>WORLD EDITION</span>"
)
FOOTER = (
    "<span>Sources: AP &middot; Reuters &middot; AFP &middot; BBC &middot; Al Jazeera &middot; Guardian &middot; ABC (Aus) &middot; "
    "Focus Taiwan &middot; France 24 &middot; Euronews &middot; CNN &middot; Times of Israel &middot; Korea Herald &middot; Xinhua &middot; Irrawaddy &middot; ESPN &middot; USGS</span>"
    "<span>Sat 28 Nov 2026 = day 332, week 48</span>"
)

REGION_LABELS = {
    "Caucasus & Central Asia": "Caucasus & C. Asia",
    "World": "Markets & Science",
}

LAYOUT = {"toph": 286, "leadw": 392, "illh": 112, "maph": 266, "sch": 64}
MAP_VIEW = (20, 212)  # map units: from lat ~65N down to ~46S

LEAD = {
    "n": 1,
    "region": "East Asia",
    "kicker": "No. 1 · LEAD · TAIWAN LOCAL ELECTIONS",
    "head": "Taiwan votes: ruling DPP doubles its local wins, KMT keeps Taipei",
    "body": (
        "About 11,000 posts filled. The DPP won 10 city and county chiefs, up from 5 in 2022, its best result in a decade; "
        "the opposition KMT took 11, plus 1 backed independent. Mayor <b>Chiang Wan-an</b> (KMT) re-elected in Taipei with 53.7%. A key test for President Lai Ching-te before the 2028 race."
    ),
    "lon": 121.5,
    "lat": 25.0,
    "off": (8, 6),
}

STORIES = [
    # ---------------- Europe
    {"region": "Europe", "icon": "missile", "lon": 39.9, "lat": 47.8, "off": (8, -8),
     "head": "Russia-Ukraine energy war:",
     "detail": "Ukrainian drones hit Novoshakhtinsk refinery; Russian attacks kill 10 civilians in a day."},
    {"region": "Europe", "icon": "protest", "lon": 19.8, "lat": 41.3, "off": (2, 9),
     "head": "Albania: tear gas on anti-Rama rally,",
     "detail": "Tirana, Independence Day; 30 hurt, 3 held."},
    {"region": "Europe", "icon": "migration", "lon": 24.9, "lat": 35.2, "off": (-6, 11),
     "head": "Greece: 1,100+ migrants reach Crete",
     "detail": "in 2 days from Libya; 2 bodies found."},
    {"region": "Europe", "icon": "oil", "lon": 1.43, "lat": 38.91, "off": (-12, 8),
     "head": "Spain: capsized tanker with 7,000t diesel",
     "detail": "off Ibiza to be towed to Cartagena."},
    {"region": "Europe", "icon": "religion", "lon": 12.45, "lat": 41.9, "off": (-2, 9),
     "head": "Pope Leo XIV", "detail": "urges dialogue at St Augustine conference."},
    {"region": "Europe", "icon": "football", "lon": -2.29, "lat": 53.46, "off": (-12, -8),
     "head": "Football shocks:",
     "detail": "Brentford win 4-0 at Man Utd; Alavés beat Real Madrid 2-1; Inter 4-0 Genoa."},
    {"region": "Europe", "icon": "tennis", "lon": 11.34, "lat": 44.49, "off": (0, -13),
     "head": "Davis Cup: Spain beat GB 2-0;", "detail": "final v Italy."},
    {"region": "Europe", "icon": "rugby", "lon": -0.34, "lat": 51.46, "off": (-14, 3),
     "head": "Rugby: New Zealand 26-8 England."},
    # ---------------- Caucasus & Central Asia
    {"region": "Caucasus & Central Asia", "icon": "protest", "lon": 44.8, "lat": 41.7, "off": (-4, -9),
     "head": "Georgia: tens of thousands rally for EU",
     "detail": "in Tbilisi, 2 years into protests."},
    {"region": "Caucasus & Central Asia", "icon": "storm", "lon": 76.9, "lat": 52.3,
     "head": "Kazakhstan: storm alerts nationwide;",
     "detail": "winds 30 m/s, border road shut."},
    # ---------------- Middle East
    {"region": "Middle East", "icon": "missile", "lon": 46.7, "lat": 24.7, "off": (6, 6),
     "head": "Saudis down Houthi missiles",
     "detail": "aimed at Riyadh and Jazan."},
    {"region": "Middle East", "icon": "conflict", "lon": 44.2, "lat": 15.35, "off": (-8, 3),
     "head": "Yemen: Saudi-led strikes hit Sanaa,", "detail": "15 hurt; Mokha plant ablaze."},
    {"region": "Middle East", "icon": "conflict", "lon": 34.45, "lat": 31.5, "off": (-10, 8),
     "head": "Gaza: strike kills 2 MSF clinic guards;", "detail": "Israel says they were Hamas."},
    {"region": "Middle East", "icon": "people", "lon": 35.2, "lat": 31.9, "off": (-13, -3),
     "head": "West Bank: settlers wound 6,", "detail": "seize 3 homes."},
    {"region": "Middle East", "icon": "politics", "lon": 35.2, "lat": 31.77, "off": (-3, -13),
     "head": "Israel: Netanyahu offers Eisenkot", "detail": "first turn as PM in a unity deal."},
    {"region": "Middle East", "icon": "election", "lon": 35.3, "lat": 31.7, "off": (3, 14),
     "head": "8 nations urge Palestinian polls", "detail": "in early 2027."},
    {"region": "Middle East", "icon": "diplomacy", "lon": 44.36, "lat": 33.31, "off": (3, -10),
     "head": "Iran warns Iraq", "detail": "not to be “Trump's tool” over border closures."},
    {"region": "Middle East", "icon": "law", "lon": 61.26, "lat": 26.63, "off": (4, -9),
     "head": "Iran: gunmen kill Sunni cleric", "detail": "in Sistan-Baluchestan."},
    {"region": "Middle East", "icon": "ship", "lon": 48.2, "lat": 13.98, "off": (2, 9),
     "head": "Somali gunmen hijack ship", "detail": "Marsa Virgo off Yemen."},
    {"region": "Middle East", "icon": "racing", "lon": 51.45, "lat": 25.49, "off": (8, 4),
     "head": "F1 Qatar: Russell on pole."},
    # ---------------- Africa
    {"region": "Africa", "icon": "virus", "lon": 23.6, "lat": -3.0,
     "head": "DR Congo Ebola deaths pass 6,000;", "detail": "12,254 cases."},
    {"region": "Africa", "icon": "election", "lon": 3.06, "lat": 36.75, "off": (0, 12),
     "head": "Algeria local polls:", "detail": "34.5% turnout at close."},
    {"region": "Africa", "icon": "election", "lon": 7.5, "lat": 9.06,
     "head": "Nigeria tests 2027 voting kit", "detail": "in 8,838 wards."},
    {"region": "Africa", "icon": "conflict", "lon": 45.2, "lat": 4.74, "off": (6, 4),
     "head": "Somalia: strikes kill 2 al-Shabaab chiefs."},
    {"region": "Africa", "icon": "politics", "lon": 31.6, "lat": 4.85,
     "head": "South Sudan extends voter sign-up", "detail": "to 5 Dec."},
    {"region": "Africa", "icon": "death", "lon": 27.5, "lat": -32.0,
     "head": "S. Africa: state funeral", "detail": "for ex-deputy president Mlambo-Ngcuka."},
    # ---------------- East Asia
    {"region": "East Asia", "icon": "diplomacy", "lon": 126.98, "lat": 37.57, "off": (-9, -6),
     "head": "Seoul watches for Kim trip to China", "detail": "to meet Xi."},
    {"region": "East Asia", "icon": "tech", "lon": 129.11, "lat": 37.52, "off": (8, -2),
     "head": "S. Korea breaks ground on AI hub:", "detail": "up to $89.8bn, 2.4 GW."},
    {"region": "East Asia", "icon": "plane", "lon": 113.58, "lat": 22.27, "off": (-8, 6),
     "head": "China's J-35A stealth jet", "detail": "lands at Zhuhai for air show."},
    # ---------------- South Asia
    {"region": "South Asia", "icon": "accident", "lon": 71.15, "lat": 34.87, "off": (-6, -6),
     "head": "Afghanistan: depot blast kills 10 students,", "detail": "110 hurt."},
    {"region": "South Asia", "icon": "protest", "lon": 91.18, "lat": 23.46, "off": (-2, 9),
     "head": "Bangladesh: Awami-BNP clashes;", "detail": "ex-MPs' homes burned."},
    {"region": "South Asia", "icon": "trophy", "lon": 77.41, "lat": 23.26, "off": (-4, 8),
     "head": "Hockey: India women beat China 3-1", "detail": "for Asian title."},
    # ---------------- Southeast Asia
    {"region": "Southeast Asia", "icon": "plane", "lon": 97.0, "lat": 19.85, "off": (-4, -3),
     "head": "Myanmar: airstrike on wedding kills 21;", "detail": "60+ dead in 3 days."},
    {"region": "Southeast Asia", "icon": "election", "lon": 110.35, "lat": 1.55,
     "head": "Malaysia: Sarawak's GPS wins 29 seats unopposed."},
    # ---------------- Oceania
    {"region": "Oceania", "icon": "election", "lon": 144.96, "lat": -37.8,
     "head": "Australia: Labor ousted in Victoria", "detail": "after 12 years; Jess Wilson to be premier."},
    # ---------------- North America
    {"region": "North America", "icon": "quake", "lon": -118.4, "lat": 33.9, "off": (-10, 4),
     "head": "M5.0 quake off Los Angeles;", "detail": "80+ aftershocks, LAX windows broken."},
    {"region": "North America", "icon": "shopping", "lon": -74.0, "lat": 40.7, "off": (12, -2),
     "head": "Record Black Friday:", "detail": "$13.1bn spent online in US, +11.1%."},
    {"region": "North America", "icon": "music", "lon": -118.78, "lat": 34.03, "off": (-8, -9),
     "head": "Beach Boys' Mike Love dies at 85."},
    {"region": "North America", "icon": "football", "lon": -87.55, "lat": 33.2, "off": (-2, 9),
     "head": "Auburn stun No. 6 Alabama 30-23."},
    {"region": "North America", "icon": "snow", "lon": -72.8, "lat": 43.6, "off": (0, -11),
     "head": "Skiing: Robinson (NZ) beats Shiffrin."},
    # ---------------- Latin America
    {"region": "Latin America", "icon": "trophy", "lon": -56.16, "lat": -34.9, "off": (9, 2),
     "head": "Palmeiras win 4th Libertadores,", "detail": "1-0 v Estudiantes in Montevideo."},
    {"region": "Latin America", "icon": "law", "lon": -59.5, "lat": -51.7, "off": (12, -10),
     "head": "Falklands oil: court rejects Argentina,", "detail": "18-3."},
    {"region": "Latin America", "icon": "law", "lon": -57.58, "lat": -25.28, "off": (-9, 3),
     "head": "Paraguay: ex-minister held", "detail": "over Ueno Bank collapse."},
    {"region": "Latin America", "icon": "flood", "lon": -79.9, "lat": -2.2, "off": (-9, 0),
     "head": "El Niño floods hit Ecuador, Peru;", "detail": "34 dead in Ecuador."},
    {"region": "Latin America", "icon": "accident", "lon": -87.64, "lat": 14.53, "off": (-9, 4),
     "head": "Honduras bus crash kills 9."},
    {"region": "Latin America", "icon": "snow", "lon": -99.13, "lat": 19.43, "off": (-9, -3),
     "head": "Mexico: first winter storm,", "detail": "sleet near capital."},
    {"region": "Latin America", "icon": "boxing", "lon": -66.11, "lat": 18.47, "off": (8, -3),
     "head": "Boxing great Alfredo Escalera dies, 74."},
    # ---------------- Markets & science
    {"region": "World", "icon": "money", "lon": None, "lat": None,
     "head": "Bitcoin slips below $60,000,", "detail": "~20% down in November."},
    {"region": "World", "icon": "space", "lon": -80.6, "lat": 28.4, "off": (9, 5),
     "head": "Space: Falcon 9 launch scrubbed;", "detail": "Cygnus NG-25 set for ISS run."},
]

COLUMNS = [
    ["Europe", "Caucasus & Central Asia"],
    ["Middle East", "Oceania", "World"],
    ["East Asia", "South Asia", "Southeast Asia", "North America"],
    ["Africa", "Latin America"],
]

# number the stories in reading order (lead = 1, then column by column)
_order = [r for c in COLUMNS for r in c]
STORIES.sort(key=lambda st: _order.index(st["region"]))
for _i, _st in enumerate(STORIES):
    _st["n"] = _i + 2
MAST_RIGHT = MAST_RIGHT.format(count=len(STORIES) + 1)


def num_of(head_start):
    return next(s["n"] for s in STORIES if s["head"].startswith(head_start))


NUMBERS = [
    ("M5.0", "quake off Los Angeles"),
    ("6,025", "Ebola deaths, DR Congo"),
    ("$13.1bn", "US Black Friday online"),
    ("5 → 10", "DPP local posts, Taiwan"),
    ("1,100+", "migrants reach Crete"),
    ("21", "killed at Myanmar wedding"),
    ("<$60k", "Bitcoin price"),
]

SCENE_STRIP = [
    ("ukraine", num_of("Russia-Ukraine"), "Drones hit refinery"),
    ("riyadh", num_of("Saudis down"), "Missiles downed over Riyadh"),
    ("gaza", num_of("Gaza:"), "Gaza City clinic struck"),
    ("crete", num_of("Greece:"), "Migrant boats reach Crete"),
    ("ebola", num_of("DR Congo"), "Ebola toll passes 6,000"),
    ("victoria", num_of("Australia:"), "Victoria changes government"),
    ("quake", num_of("M5.0"), "Quake shakes L.A."),
    ("trophy", num_of("Palmeiras"), "Palmeiras' 4th Libertadores"),
]

SCORE_BOX = (
    '<div class="sc" style="margin-top:4px"><div class="art" style="height:46px">'
    '<svg viewBox="0 0 246 46" width="100%" height="46" xmlns="http://www.w3.org/2000/svg" font-family="Inter">'
    '<rect width="246" height="46" fill="#1d5a36"/><path d="M0 40h246" stroke="#fff" stroke-opacity=".4"/>'
    '<rect x="26" y="4" width="194" height="26" rx="3" fill="#111" stroke="#f4c96b"/>'
    '<text x="100" y="22" text-anchor="end" font-size="11" font-weight="800" fill="#fff">MAN UTD</text>'
    '<text x="123" y="23" text-anchor="middle" font-size="14" font-weight="900" fill="#f4c96b">0-4</text>'
    '<text x="146" y="22" font-size="11" font-weight="800" fill="#fff">BRENTFORD</text>'
    '<text x="123" y="42" text-anchor="middle" font-size="8.5" font-weight="700" fill="#fff">OLD TRAFFORD &#183; FIRST WIN THERE SINCE 1937</text>'
    '</svg></div></div>'
)
EXTRAS = {0: SCORE_BOX}

_sq = lambda x, y, c: f'<rect x="{x}" y="{y}" width="15" height="15" rx="2" fill="{c}"/>'
_grid = "".join(
    _sq(i % 11 * 18, i // 11 * 18, "#1d4fa0" if i < 11 else ("#1f8a4c" if i < 21 else "#888"))
    for i in range(22)
)

LEAD_SVG = f"""<svg viewBox="0 0 392 112" width="392" height="112" xmlns="http://www.w3.org/2000/svg" font-family="Inter">
<rect width="392" height="112" fill="#f3efe6"/>
<circle cx="40" cy="26" r="13" fill="#f4c96b"/>
<g fill="#b9c3cc"><rect x="0" y="70" width="18" height="34"/><rect x="20" y="62" width="14" height="42"/><rect x="96" y="66" width="18" height="38"/><rect x="116" y="76" width="16" height="28"/></g>
<g fill="#5d7183">
 <path d="M58 104V44h5v-6h-3l6-22 6 22h-3v6h5v60z"/>
 <path d="M55 52h22l-2 5H57zM55 62h22l-2 5H57zM55 72h22l-2 5H57zM55 82h22l-2 5H57zM55 92h22l-2 5H57z" fill="#7d90a2"/>
 <rect x="65" y="4" width="2" height="12"/>
</g>
<rect x="0" y="104" width="140" height="8" fill="#5d7183"/>
<text x="66" y="111" text-anchor="middle" font-size="7" font-weight="800" fill="#fff">TAIPEI</text>
<g transform="translate(140,30)">
 <rect x="0" y="26" width="48" height="38" rx="3" fill="#fff" stroke="#222" stroke-width="2"/>
 <rect x="11" y="31" width="26" height="4" rx="2" fill="#222"/>
 <text x="24" y="54" text-anchor="middle" font-weight="900" font-size="10" fill="#222">VOTE</text>
 <g transform="rotate(-8 24 14)"><rect x="13" y="2" width="21" height="27" fill="#fff" stroke="#222" stroke-width="1.4"/>
 <path d="M17 11l3 3 7-7" fill="none" stroke="#b3202e" stroke-width="2.2"/></g>
</g>
<g transform="translate(196,10)">
 <text x="0" y="9" font-size="10" font-weight="900" fill="#222">22 CITY &amp; COUNTY CHIEFS</text>
 <g transform="translate(0,16)">{_grid}</g>
 <text x="0" y="66" font-size="11" font-weight="900" fill="#1d4fa0">KMT 11</text>
 <text x="52" y="66" font-size="11" font-weight="900" fill="#1f8a4c">DPP 10</text>
 <text x="104" y="66" font-size="11" font-weight="900" fill="#666">IND 1</text>
 <text x="0" y="84" font-size="9.5" font-weight="700" fill="#333">DPP in 2022: 5 &#8594; now 10</text>
 <text x="0" y="97" font-size="9.5" font-weight="700" fill="#333">Taipei: Chiang 53.7% v Shen 45.7%</text>
</g>
</svg>"""
