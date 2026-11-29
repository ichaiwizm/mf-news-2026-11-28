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

# region -> list of (icon, text, lon, lat)
BRIEFS = [
    ("Europe", [
        ("missile", "Russia says it downed 1,246 Ukrainian drones overnight", 37.6, 55.8),
        ("protest", "Albania: tear gas at anti-Rama rally; 30 hurt", 19.8, 41.3),
        ("oil", "Spain: capsized diesel tanker towed; Murcia objects", 1.4, 38.9),
        ("football", "Brentford win 4-0 at Man Utd; Alavés beat Real 2-1", -2.3, 53.5),
        ("tennis", "Davis Cup: Spain beat GB 2-0, face Italy in final", 11.3, 44.5),
        ("religion", "Pope Leo XIV urges dialogue (St Augustine talk)", 12.5, 41.9),
    ]),
    ("Caucasus & C. Asia", [
        ("protest", "Georgia: tens of thousands rally for EU in Tbilisi", 44.8, 41.7),
        ("storm", "Kazakhstan: storm alerts in most regions", 76.9, 52.3),
        ("trophy", "Chess: Uzbek Sindarov holds Gukesh, title match 2-2", 6.2, 46.2),
    ]),
    ("Middle East", [
        ("politics", "Israel: Netanyahu offers Eisenkot 1st turn as PM", 35.2, 31.8),
        ("people", "West Bank: settlers wound 6, seize 3 homes", 35.2, 31.9),
        ("election", "8 nations urge Palestinian polls in early 2027", 35.3, 31.7),
        ("diplomacy", "Iran warns Iraq not to be “Trump's tool”", 44.4, 33.3),
        ("ship", "Somali gunmen hijack ship Marsa Virgo off Yemen", 48.2, 14.0),
        ("racing", "F1 Qatar GP: George Russell takes pole", 51.5, 25.5),
    ]),
    ("Africa", [
        ("election", "Algeria local elections: 34.5% turnout", 3.1, 36.8),
        ("election", "Nigeria tests 2027 voting kit in 8,838 wards", 7.5, 9.1),
        ("politics", "South Sudan extends voter sign-up to 5 Dec", 31.6, 4.9),
        ("death", "S. Africa: state funeral for Mlambo-Ngcuka, 71", 27.5, -32.0),
    ]),
    ("East Asia", [
        ("diplomacy", "Seoul watches for Kim Jong Un trip to China", 127.0, 37.6),
        ("tech", "S. Korea breaks ground on $89.8bn AI data hub", 129.1, 37.5),
        ("plane", "China's J-35A stealth jet lands at Zhuhai", 113.6, 22.3),
    ]),
    ("South Asia", [
        ("accident", "Afghanistan: depot blast kills 10 students", 71.2, 34.9),
        ("protest", "Bangladesh: Awami League-BNP clashes", 91.2, 23.5),
        ("trophy", "Hockey: India women beat China 3-1 for Asian title", 77.4, 23.3),
    ]),
    ("Southeast Asia", [
        ("plane", "Myanmar: airstrike on wedding kills 21", 97.0, 19.9),
        ("election", "Malaysia: Sarawak's GPS wins 29 seats unopposed", 110.4, 1.6),
    ]),
    ("North America", [
        ("shopping", "US Black Friday online sales hit record $13.1bn", -74.0, 40.7),
        ("music", "Beach Boys co-founder Mike Love dies at 85", -118.8, 34.0),
        ("football", "College football: Auburn stun No. 6 Alabama 30-23", -87.6, 33.2),
        ("snow", "Skiing: Alice Robinson (NZ) beats Shiffrin", -72.8, 43.6),
    ]),
    ("Latin America", [
        ("trophy", "Palmeiras win 4th Copa Libertadores, 1-0", -56.2, -34.9),
        ("law", "Falklands oil: tribunal rejects Argentina, 18-3", -59.5, -51.7),
        ("flood", "El Niño floods: 34 dead in Ecuador; Peru hit", -79.9, -2.2),
        ("accident", "Honduras: bus crash kills 9", -87.6, 14.5),
        ("snow", "Mexico: first winter storm brings sleet", -99.1, 19.4),
        ("boxing", "Boxer Alfredo Escalera dies at 74", -66.1, 18.5),
    ]),
    ("Oceania", [
        ("cricket", "Cricket: NZ all out 356, India 116/6 in 2nd Test", 172.6, -43.5),
        ("leaf", "NZ: invasive clams spread beyond Waikato zone", 176.0, -38.4),
        ("rugby", "Rugby: Italy edge Fiji 23-21 in London", -0.1, 51.5),
    ]),
    ("Markets & Science", [
        ("money", "Bitcoin slips below $60,000; down 20%+ in Nov", None, None),
        ("space", "Falcon 9 launch scrubbed; Cygnus set for ISS", -80.6, 28.4),
    ]),
]

NUMBERS = [
    ("$13.1bn", "US Black Friday online"),
    ("<$60k", "Bitcoin"),
    ("21", "killed at Myanmar wedding"),
    ("18–3", "Falklands oil ruling"),
    ("$89.8bn", "Korean AI hub"),
    ("4-0", "Brentford at Old Trafford"),
]

BRIEF_SPLIT = 5  # first 5 regions in the left brief column
LAYOUT = {"ph": 228, "arth": 132, "leftw": 330, "maph": 168}
FOOTER = (
    "<span>Sources: AP &middot; Reuters &middot; AFP &middot; BBC &middot; Al Jazeera &middot; Guardian &middot; ABC (Aus) &middot; "
    "Focus Taiwan &middot; Kyiv Independent &middot; France 24 &middot; Euronews &middot; CNN &middot; Korea Herald &middot; Xinhua &middot; ESPN &middot; USGS</span>"
    "<span>Sat 28 Nov 2026 = day 332</span>"
)
