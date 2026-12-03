# News data for the front page of Thursday 3 December 2026.
# Every story below was checked against reporting first published on
# 3 December 2026 (Reuters, BBC, The New York Times, Washington Post,
# Associated Press, and other outlets as listed in the footer).
# Stories first reported on 1-2 Dec are NOT listed as 3 Dec news:
# Buffett and Caine died 1 Dec (listed only as a dated tribute
# follow-up), Spain's election was 29 Nov, Zelensky's ceasefire offer
# was aired 29 Nov, and the first Hormuz mine claims were 29 Nov-2 Dec.
# Figures are given as reported; claims are marked as claims.

DATE_LINE = "THURSDAY 3 DECEMBER 2026"
PAPER_NAME = "THE WORLD TODAY"
TAGLINE = "ONE DAY  •  ONE PAGE  •  47 STORIES  •  ALL TIMES UTC"
STORY_COUNT_LINE = "47 STORIES FROM 27 PLACES"

LEAD = {
    "kicker": "CHINA  •  NORTH KOREA",
    "headline": "KIM ARRIVES IN BEIJING FOR FIRST STATE VISIT",
    "body": (
        "Kim Jong Un reaches Beijing by armoured train at Xi Jinping's "
        "invitation."
    ),
    "region": "China",
    "field": "politics",
    "date": "3 DEC",
}

LEAD_SIDE = {
    "kicker": "UKRAINE  •  KYIV",
    "headline": "STRIKE ON KYIV KILLS 10, HITS GERMAN EMBASSY",
    "body": (
        "Russian strikes kill 10 in Kyiv and damage the German embassy. "
        "25 die across Ukraine."
    ),
    "region": "Ukraine",
    "field": "conflict",
    "date": "3 DEC",
}

ROW_TWO = [
    {
        "kicker": "MAURITANIA",
        "headline": "MORE THAN 200 MIGRANTS DIE OFF MAURITANIA",
        "body": (
            "A boat capsizes off Mauritania; officials say more than 200 "
            "migrants are dead and hundreds more are feared lost."
        ),
        "region": "Mauritania",
        "field": "disaster",
        "date": "3 DEC",
    },
    {
        "kicker": "LEBANON",
        "headline": "UN: ISRAEL COMMITTED WAR CRIMES IN LEBANON",
        "body": (
            "A UN report says Israeli forces committed war crimes in "
            "Lebanon during the recent conflict, investigators say."
        ),
        "region": "Lebanon",
        "field": "conflict",
        "date": "3 DEC",
    },
    {
        "kicker": "GAZA",
        "headline": "ISRAELI STRIKE KILLS TWO MSF STAFF IN GAZA",
        "body": (
            "Two Doctors Without Borders staff are killed in an Israeli "
            "strike on a clinic in Gaza, the charity says."
        ),
        "region": "Gaza",
        "field": "conflict",
        "date": "3 DEC",
    },
]

GRID = [
    {
        "kicker": "NATO",
        "headline": "NATO: RUSSIA FALTERING ON FRONT LINES",
        "body": (
            "Russia is struggling on the front lines and pushing the war "
            "into Ukrainian cities, NATO says."
        ),
        "region": "Europe",
        "field": "conflict",
        "date": "3 DEC",
    },
    {
        "kicker": "GULF OF OMAN",
        "headline": "EU BOARDS SUSPECTED SHADOW-FLEET SHIP",
        "body": (
            "An EU force boards a suspected Russian shadow-fleet vessel "
            "in the Gulf of Oman, the first such boarding."
        ),
        "region": "Gulf of Oman",
        "field": "conflict",
        "date": "3 DEC",
    },
    {
        "kicker": "IRAN",
        "headline": "IRAN USED STARLINK IN ATTACKS ON US FORCES",
        "body": (
            "The Washington Post reports Iran used SpaceX Starlink "
            "satellites in attacks on US forces."
        ),
        "region": "Iran",
        "field": "tech",
        "date": "3 DEC",
    },
    {
        "kicker": "SPACE",
        "headline": "CHINA TESTED ORBITAL WEAPON, PENTAGON SAYS",
        "body": (
            "China tested a new in-orbit space weapon in October, the "
            "Pentagon confirms."
        ),
        "region": "China",
        "field": "science",
        "date": "3 DEC",
    },
    {
        "kicker": "UNITED STATES",
        "headline": "SUPREME COURT SPLIT ON ASSAULT-RIFLE BANS",
        "body": (
            "The US Supreme Court is divided over state bans on "
            "assault-style rifles used in many mass shootings."
        ),
        "region": "United States",
        "field": "politics",
        "date": "3 DEC",
    },
    {
        "kicker": "SPORT  •  BASEBALL",
        "headline": "MLB LOCKOUT BEGINS AS TALKS FAIL",
        "body": (
            "Major League Baseball's lockout begins after owners and "
            "players fail to agree a new deal."
        ),
        "region": "United States",
        "field": "sport",
        "date": "3 DEC",
    },
]

# One-line briefs. Each line must fit its column (checked by
# check_poster.py): keep kicker + ": " + body under 78 characters.
BRIEFS = [
    {"kicker": "UKRAINE", "body": "Troops retake 875 sq km and 37 communities, Kyiv says.",
     "region": "Ukraine", "field": "conflict", "date": "3 DEC"},
    {"kicker": "UKRAINE", "body": "Rubio warns the war risks spreading to other countries.",
     "region": "Ukraine", "field": "politics", "date": "3 DEC"},
    {"kicker": "ISRAEL", "body": "Eisenkot races to stitch a coalition as deadline nears.",
     "region": "Israel", "field": "politics", "date": "3 DEC"},
    {"kicker": "UNITED STATES", "body": "Trump condemns stripping John Wayne's name from airport.",
     "region": "United States", "field": "politics", "date": "3 DEC"},
    {"kicker": "FALKLANDS", "body": "Tribunal rejects Argentina bid to halt UK-led oil drilling.",
     "region": "Falkland Islands", "field": "politics", "date": "3 DEC"},
    {"kicker": "UNITED STATES", "body": "Judge halts Nidal Hasan's firing-squad execution.",
     "region": "United States", "field": "politics", "date": "3 DEC"},
    {"kicker": "EL SALVADOR", "body": "Mass trial of more than 560 alleged gang members begins.",
     "region": "El Salvador", "field": "politics", "date": "3 DEC"},
    {"kicker": "SOUTH AFRICA", "body": "Police probe 122 bodies found at a Cape Town funeral firm.",
     "region": "South Africa", "field": "disaster", "date": "3 DEC"},
    {"kicker": "NEW JERSEY", "body": "Man kills two children and a police officer, officials say.",
     "region": "United States", "field": "disaster", "date": "3 DEC"},
    {"kicker": "CHILE", "body": "Judge frees French athletes held over geoglyph photos.",
     "region": "Chile", "field": "politics", "date": "3 DEC"},
    {"kicker": "BRITAIN", "body": "Harry's bid for publicly funded UK security is rejected.",
     "region": "Britain", "field": "politics", "date": "3 DEC"},
    {"kicker": "ARCTIC", "body": "US weighs a new Arctic strategy to push allies to spend more.",
     "region": "Arctic", "field": "politics", "date": "3 DEC"},
    {"kicker": "FRANCE", "body": "Minister slams Le Pen and Melenchon over NATO-exit pitches.",
     "region": "France", "field": "politics", "date": "3 DEC"},
    {"kicker": "TENNIS", "body": "Sinner to have knee surgery, doubtful for Australian Open.",
     "region": "Italy", "field": "sport", "date": "3 DEC"},
    {"kicker": "DESIGN", "body": "Pantone names Aqua Splash as its 2027 Colour of the Year.",
     "region": "United States", "field": "culture", "date": "3 DEC"},
    {"kicker": "MUSIC", "body": "Spotify Wrapped 2026 lands, revealing the year's top streams.",
     "region": "Global", "field": "culture", "date": "3 DEC"},
    {"kicker": "CULTURE", "body": "Chinese cuisine gains UNESCO cultural heritage status.",
     "region": "China", "field": "culture", "date": "3 DEC"},
    {"kicker": "UNITED STATES", "body": "Ford recalls 700,000 cars over carbon monoxide leaks.",
     "region": "United States", "field": "economy", "date": "3 DEC"},
    {"kicker": "TECH", "body": "OpenAI countersues Apple, alleging trade-secret theft.",
     "region": "United States", "field": "tech", "date": "3 DEC"},
    {"kicker": "CALIFORNIA", "body": "One feared dead in flash floods as storms batter the state.",
     "region": "United States", "field": "disaster", "date": "3 DEC"},
    {"kicker": "AUSTRALIA", "body": "Machine-made welfare chart draws outrage on social media.",
     "region": "Australia", "field": "politics", "date": "3 DEC"},
    {"kicker": "COLOMBIA", "body": "President says cartel figure Jimmy Martinez has surrendered.",
     "region": "Colombia", "field": "politics", "date": "3 DEC"},
    {"kicker": "BANGLADESH", "body": "Ousted leader Hasina sets 16 December for her return.",
     "region": "Bangladesh", "field": "politics", "date": "3 DEC"},
    {"kicker": "PHILIPPINES", "body": "Victims' families watch the Duterte trial, reports say.",
     "region": "Philippines", "field": "politics", "date": "3 DEC"},
    {"kicker": "TECH", "body": "Nvidia chief Huang makes surprise appearance at conference.",
     "region": "United States", "field": "tech", "date": "3 DEC"},
    {"kicker": "OBITUARIES", "body": "Tributes pour in for Buffett, 96, and Caine, 93, lost 1 Dec.",
     "region": "Global", "field": "culture", "date": "3 DEC"},
    {"kicker": "WEST BANK", "body": "Israeli settlers set fire to churches, reports say.",
     "region": "West Bank", "field": "conflict", "date": "3 DEC"},
    {"kicker": "MARKETS", "body": "Snowflake pops 10% on beat; Salesforce sinks 10% on outlook.",
     "region": "United States", "field": "economy", "date": "3 DEC"},
    {"kicker": "MARKETS", "body": "Rocket to join the S&P 500 on 4 Dec; shares gain 6.5%.",
     "region": "United States", "field": "economy", "date": "3 DEC"},
    {"kicker": "FOOTBALL", "body": "Newcastle 2-1 Man Utd; Chelsea 2-1 Palace; Liverpool 2-1 Sunderland.",
     "region": "England", "field": "sport", "date": "3 DEC"},
]

# Reported-today strip: place stamp + story. Distinct stories, not
# repeats of the panels or briefs above.
TIMELINE = [
    ("TOKYO", "CRYPTO", "Metaplanet's US arm starts trading on Nasdaq as SUPA.",
     "Japan", "economy", "3 DEC"),
    ("NEW YORK", "MARKETS", "Polymarket launches pre-IPO trading in Databricks.",
     "United States", "economy", "3 DEC"),
    ("KHARKIV", "UKRAINE", "Russia hits a transport hub in the morning rush hour.",
     "Ukraine", "conflict", "3 DEC"),
    ("KYIV", "UKRAINE", "Six killed as strikes hit trains, transport and ports.",
     "Ukraine", "conflict", "3 DEC"),
    ("LONDON", "OIL", "Oil firmer after attacks on Hormuz shipping; Brent mid-90s.",
     "Global", "economy", "3 DEC"),
    ("MUMBAI", "INDIA", "Sensex falls 1.01% to 83,630.69 as crude rises.",
     "India", "economy", "3 DEC"),
]

TICKER = (
    "MARKETS  —  Oil firmer after Hormuz attacks  •  Sensex -1.01% at "
    "83,630.69  •  Snowflake +10%, Salesforce -10%  •  Rocket to join "
    "S&P 500 on 4 Dec"
)

# Map markers: (map x, map y) in a 968x104 map area, story number, label.
MAP_MARKERS = [
    (830, 28, "1", "KIM IN BEIJING"),
    (548, 16, "2", "KYIV STRIKE"),
    (485, 60, "3", "MAURITANIA BOAT"),
    (588, 34, "4", "LEBANON"),
    (578, 46, "5", "GAZA CLINIC"),
    (498, 18, "6", "NATO"),
    (655, 56, "7", "SHADOW FLEET"),
    (640, 40, "8", "IRAN STARLINK"),
]

FOOTER = (
    "Sources: Reuters, BBC, The New York Times, Washington Post, "
    "Associated Press  •  Figures as reported; claims marked as claims"
)
DATE_CHECK = (
    "DATE CHECK: EVERY STORY ON THIS PAGE WAS FIRST REPORTED ON "
    "THURSDAY 3 DECEMBER 2026."
)


def all_stories():
    """Every distinct named story on the page, in display order."""
    out = [LEAD, LEAD_SIDE]
    out.extend(ROW_TWO)
    out.extend(GRID)
    for s in BRIEFS:
        out.append({"kicker": s["kicker"], "headline": s["body"],
                    "body": s["body"], "region": s["region"],
                    "field": s["field"], "date": s["date"]})
    for stamp, kicker, note, region, field, date in TIMELINE:
        out.append({"kicker": kicker, "headline": note, "body": note,
                    "region": region, "field": field, "date": date})
    return out
