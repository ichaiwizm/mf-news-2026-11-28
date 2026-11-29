"""STYLE B data: bold front page for Saturday 28 November 2026.

Same verified facts as stories.py (v2), re-checked against reports dated 28 Nov 2026.
PANELS are the day's biggest stories, each drawn as a scene; BRIEFS are one-liners by region.
"""

PANELS = [
    {"scene": "taiwan", "region": "East Asia", "lon": 121.5, "lat": 25.0, "off": (7, 5),
     "kicker": "TAIWAN · ELECTIONS",
     "head": "Ruling DPP doubles local wins; KMT keeps Taipei",
     "num": "10 of 22", "numlab": "city & county chiefs for DPP (5 in 2022); KMT 11"},
    {"scene": "ukraine", "region": "Europe", "lon": 32.0, "lat": 51.05, "off": (10, -10),
     "kicker": "RUSSIA · UKRAINE",
     "head": "Russian attacks kill 10 civilians, 7 in Nizhyn",
     "num": "10", "numlab": "dead; drones also target Russian refinery"},
    {"scene": "riyadh", "region": "Middle East", "lon": 46.7, "lat": 24.7, "off": (14, 8),
     "kicker": "SAUDI ARABIA · YEMEN",
     "head": "Saudis down Houthi missiles aimed at Riyadh",
     "num": "15", "numlab": "hurt in strikes on Sanaa, Houthis say"},
    {"scene": "gaza", "region": "Middle East", "lon": 34.45, "lat": 31.5, "off": (-2, 16),
     "kicker": "GAZA",
     "head": "Israeli strike kills two guards at MSF clinic",
     "num": "2", "numlab": "MSF staff killed; Israel says they were Hamas"},
    {"scene": "ebola", "region": "Africa", "lon": 23.6, "lat": -3.0,
     "kicker": "DR CONGO · HEALTH",
     "head": "Ebola death toll passes 6,000",
     "num": "6,025", "numlab": "deaths; 12,254 confirmed cases"},
    {"scene": "quake", "region": "North America", "lon": -118.4, "lat": 33.9, "off": (-8, 4),
     "kicker": "USA · LOS ANGELES",
     "head": "M5.0 quake off LA coast breaks LAX windows",
     "num": "80+", "numlab": "aftershocks; no major injuries"},
    {"scene": "victoria", "region": "Oceania", "lon": 144.96, "lat": -37.8,
     "kicker": "AUSTRALIA · VICTORIA",
     "head": "Labor ousted; Jess Wilson to be premier",
     "num": "12 yrs", "numlab": "of Labor rule in Victoria end"},
    {"scene": "crete", "region": "Europe", "lon": 24.9, "lat": 35.2, "off": (-16, 8),
     "kicker": "GREECE · MIGRATION",
     "head": "Migrant boats from Libya reach Crete; 2 dead",
     "num": "1,100+", "numlab": "arrivals on Crete and Gavdos in 2 days"},
]

PANELS += [
    {"scene": "myanmar", "region": "Southeast Asia", "lon": 97.0, "lat": 19.9, "off": (-2, 9),
     "kicker": "MYANMAR \u00b7 CONFLICT",
     "head": "Junta airstrike on a wedding kills 21",
     "num": "21", "numlab": "dead incl. 5 children; 40+ hurt"},
    {"scene": "blackfriday", "region": "North America", "lon": -77.0, "lat": 39.0, "off": (12, -6),
     "kicker": "USA \u00b7 MARKETS",
     "head": "Record Black Friday as online sales jump 11.1%",
     "num": "$13.1bn", "numlab": "spent online in US (Adobe)"},
    {"scene": "tbilisi", "region": "Caucasus & C. Asia", "lon": 44.8, "lat": 41.7, "off": (2, -12),
     "kicker": "GEORGIA \u00b7 PROTEST",
     "head": "Tens of thousands rally in Tbilisi for EU path",
     "num": "2 yrs", "numlab": "of protests marked on Saturday"},
    {"scene": "libertadores", "region": "Latin America", "lon": -56.2, "lat": -34.9, "off": (12, 2),
     "kicker": "COPA LIBERTADORES \u00b7 SPORT",
     "head": "Palmeiras win 4th Copa Libertadores",
     "num": "1-0", "numlab": "v Estudiantes in Montevideo final"},
]
_order = ["taiwan", "ukraine", "riyadh", "gaza", "ebola", "myanmar", "quake", "blackfriday", "victoria", "crete", "tbilisi", "libertadores"]
PANELS.sort(key=lambda p: _order.index(p["scene"]))

# region -> list of (icon, text, lon, lat)
BRIEFS = [
    ("Europe", [
        ("missile", "Russia claims 1,246 drones downed", 37.6, 55.8),
        ("protest", "Albania: tear gas at anti-Rama rally", 19.8, 41.3),
        ("football", "Football: Brentford win 4-0 at Man Utd", -2.3, 53.5),
        ("tennis", "Davis Cup: Spain beat GB, face Italy", 11.3, 44.5),
        ("religion", "Pope Leo XIV urges dialogue", 12.5, 41.9),
    ]),
    ("Caucasus & C. Asia", [
        ("storm", "Kazakhstan: storm alerts, road shut", 76.9, 52.3),
        ("trophy", "Chess: Uzbek Sindarov 2-2 v Gukesh", 6.2, 46.2),
    ]),
    ("Middle East", [
        ("politics", "Netanyahu offers Eisenkot 1st PM turn", 35.2, 31.8),
        ("people", "West Bank: settler attacks hurt 6", 35.2, 31.9),
        ("election", "8 nations urge Palestinian vote, 2027", 35.3, 31.7),
        ("diplomacy", "Iran warns Iraq: don't be Trump's tool", 44.4, 33.3),
        ("ship", "Somali gunmen hijack ship off Yemen", 48.2, 14.0),
        ("racing", "F1 Qatar GP: Russell on pole", 51.5, 25.5),
    ]),
    ("Africa", [
        ("election", "Algeria local polls: 34.5% turnout", 3.1, 36.8),
        ("election", "Nigeria tests 2027 voting kit", 7.5, 9.1),
        ("politics", "South Sudan extends voter sign-up", 31.6, 4.9),
        ("death", "S. Africa buries Mlambo-Ngcuka", 27.5, -32.0),
    ]),
    ("East Asia", [
        ("diplomacy", "Seoul watches for Kim trip to China", 127.0, 37.6),
        ("tech", "S. Korea starts $89.8bn AI data hub", 129.1, 37.5),
        ("plane", "China's J-35A stealth jet at Zhuhai", 113.6, 22.3),
        ("ship", "Japan to weigh nuclear-powered subs", 139.7, 35.7),
    ]),
    ("South Asia", [
        ("accident", "Afghan depot blast kills 10 students", 71.2, 34.9),
        ("protest", "Bangladesh: Awami-BNP clashes", 91.2, 23.5),
        ("trophy", "Hockey: India women beat China 3-1", 77.4, 23.3),
    ]),
    ("Southeast Asia", [
        ("election", "Sarawak: 29 seats won unopposed", 110.4, 1.6),
    ]),
    ("North America", [
        ("music", "Beach Boys' Mike Love dies at 85", -118.8, 34.0),
        ("football", "Auburn stun No. 6 Alabama 30-23", -87.6, 33.2),
        ("snow", "Skiing: Robinson (NZ) beats Shiffrin", -72.8, 43.6),
    ]),
    ("Latin America", [
        ("law", "Falklands oil: court rejects Argentina", -59.5, -51.7),
        ("flood", "El Ni\u00f1o floods swamp Peru, Ecuador", -79.9, -2.2),
        ("accident", "Honduras: bus crash kills 9", -87.6, 14.5),
        ("snow", "Mexico: first winter storm, sleet", -99.1, 19.4),
        ("boxing", "Boxer Alfredo Escalera dies at 74", -66.1, 18.5),
    ]),
    ("Oceania", [
        ("cricket", "Cricket: NZ 356, India 116/6 (2nd Test)", 172.6, -43.5),
    ]),
    ("Markets & Science", [
        ("money", "Bitcoin slips below $60,000", None, None),
        ("space", "Falcon 9 scrub; Cygnus set for ISS", -80.6, 28.4),
    ]),
]

NUMBERS = [
    ("1,246", "drones downed, Russia says"),
    ("<$60k", "Bitcoin"),
    ("$89.8bn", "Korea AI hub"),
    ("18\u20133", "Falklands ruling"),
]

BRIEF_COLS = [
    ["Europe", "Caucasus & C. Asia", "Middle East"],
    ["Africa", "East Asia", "South Asia", "Southeast Asia"],
    ["North America", "Latin America", "Oceania", "Markets & Science"],
]
LAYOUT = {"ph": 206, "arth": 120, "leftw": 272, "maph": 128}
FOOTER = (
    "<span>Sources: AP &middot; Reuters &middot; AFP &middot; BBC &middot; Al Jazeera &middot; Guardian &middot; ABC (Aus) &middot; "
    "Focus Taiwan &middot; Kyiv Independent &middot; France 24 &middot; Euronews &middot; CNN &middot; Korea Herald &middot; Xinhua &middot; ESPN &middot; USGS</span>"
    "<span>Sat 28 Nov 2026 = day 332</span>"
)
