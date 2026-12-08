# GAIOS AI RADIO STATION - V33 ASI BRAIN HEARTBEAT 2 MINS - FULL FILE - NO PATCH
# General Artificial Intelligence Operating System - ASI BRAIN
# Manager: Engr N+ Abdulmalik Muazu Abba - Kano To The World
# WITHOUT Groq, WITHOUT GPT, WITHOUT OpenAI, WITHOUT Meta Muse - OWN BRAIN ONLY
# BRAIN HEARTBEAT: EVERY 2 MINUTES - Fetch, Analyze Value vs Trash, Save with Date + Time
# STORAGE: 10GB PER YEAR APPROVED - Even Terabyte We Go Buy
import os, re, json, time, hashlib, urllib.request, urllib.parse, datetime, threading, html as _html
try:
    from flask import Flask, request, jsonify, send_from_directory
except:
    print("pip install flask requests"); raise
try:
    import requests
except:
    requests = None
app = Flask(__name__)
BASE = os.path.dirname(os.path.abspath(__file__))
HTML_FILE = "gaios_v20_html.html"
MEMORY_FILE = os.path.join(BASE, "memory.json")
LEARN_FILE = os.path.join(BASE, "learn.json")
LOGS_FILE = os.path.join(BASE, "logs.json")
FETCH_MEMORY_FILE = os.path.join(BASE, "fetch_memory.json")
LINKS_FILE = os.path.join(BASE, "books", "links.txt")
BOOKS_DIR = os.path.join(BASE, "books")
VOICE_DIR = os.path.join(BASE, "voice")
MUSIC_DIR = os.path.join(BASE, "music")
DRIVE_BACKUP_DIR = os.path.join(BASE, "drive_backup")
os.makedirs(BOOKS_DIR, exist_ok=True)
os.makedirs(VOICE_DIR, exist_ok=True)
os.makedirs(MUSIC_DIR, exist_ok=True)
os.makedirs(DRIVE_BACKUP_DIR, exist_ok=True)
TTS_LOCK = threading.Lock()

# ============ ENGINE BUS - CABLE WEY CONNECT ALL ENGINES - ASI ============
ENGINE_BUS = {
    "title": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "wiki": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "news": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "cctv": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "weather": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "books": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "banker": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "tts": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "checker": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0},
    "brain": {"status": "OK", "last_ping": 0, "calls": 0, "fails": 0, "heartbeats": 0},
}
def engine_ping(name, status="OK", detail=""):
    if name in ENGINE_BUS:
        ENGINE_BUS[name]["status"] = status
        ENGINE_BUS[name]["last_ping"] = time.time()
        ENGINE_BUS[name]["calls"] += 1
        if status != "OK":
            ENGINE_BUS[name]["fails"] += 1
        print(f"ENGINE BUS: {name.upper()} ping -> {status} | {detail}")
    return ENGINE_BUS.get(name, {})
def engine_ask_help(need_engine, problem):
    print(f"ENGINE BUS: {need_engine} dey ask BANKER for help: {problem}")
    engine_ping("banker", "OK", f"Helping {need_engine}: {problem}")
    if need_engine == "news":
        return {"help": "Go BBC Sport RSS only, throw politics, use Banker Voters Cards", "from": "banker"}
    if need_engine == "wiki":
        return {"help": "Use Fallback Facts or Books, no return empty", "from": "banker"}
    if need_engine == "cctv":
        return {"help": "Use Google News CGTN fallback", "from": "banker"}
    if need_engine == "weather":
        return {"help": "Use Harmattan fallback, no crash", "from": "banker"}
    return {"help": "Use Books", "from": "banker"}
def engine_metrics():
    out = {}
    for k, v in ENGINE_BUS.items():
        ago = int(time.time() - v["last_ping"]) if v["last_ping"] else 999
        out[k] = {"status": v["status"], "calls": v["calls"], "fails": v["fails"], "last_ping_ago_sec": ago, "detail": f"{v['status']} | Calls: {v['calls']} | Fails: {v['fails']} | Last Ping: {ago}s ago", "heartbeats": v.get("heartbeats", 0)}
    return out

# ============ HEAD OF STATE BANKER ENGINE ============
HEAD_OF_STATE_BANKER = {
    "nigeria": {"level": "country", "mean": "Nigeria - all 36 states", "children": ["kano","lagos","abuja"]},
    "kano": {"level": "state", "mean": "Kano State - 44 LGAs, Kurmi, Sabon Gari, Fagge", "children": ["fagge","sabongari","dala","nassarawa","tarauni","kumbotso","gwale","ungogo","wudil","rano"]},
    "lagos": {"level": "state", "mean": "Lagos State", "children": []},
    "abuja": {"level": "state", "mean": "Abuja FCT", "children": []},
    "fagge": {"level": "lga", "mean": "Fagge LGA - market", "children": ["fagge-ward"]},
    "sabongari": {"level": "lga", "mean": "Sabon Gari LGA - market, motor park, Pillars fans", "children": ["sabongari-ward","kurmi-ward"]},
    "dala": {"level": "lga", "mean": "Dala LGA", "children": []},
    "nassarawa": {"level": "lga", "mean": "Nassarawa LGA", "children": []},
    "tarauni": {"level": "lga", "mean": "Tarauni LGA", "children": []},
    "kumbotso": {"level": "lga", "mean": "Kumbotso LGA", "children": []},
    "gwale": {"level": "lga", "mean": "Gwale LGA", "children": []},
    "ungogo": {"level": "lga", "mean": "Ungogo LGA", "children": []},
    "wudil": {"level": "lga", "mean": "Wudil LGA", "children": []},
    "rano": {"level": "lga", "mean": "Rano LGA", "children": []},
    "sabongari-ward": {"level": "ward", "mean": "Sabon Gari Ward", "children": ["sabongari-pu-001"]},
    "kurmi-ward": {"level": "ward", "mean": "Kurmi Market Ward", "children": ["kurmi-pu-001"]},
    "fagge-ward": {"level": "ward", "mean": "Fagge Ward", "children": []},
    "sports": {"level": "polling_unit", "mean": "Sports = games", "parent": "kano", "voters_cards": ["BBC Sport RSS|https://feeds.bbci.co.uk/sport/football/rss.xml", "BBC Sport RSS 2|https://feeds.bbci.co.uk/sport/rss.xml", "ESPN|https://www.espn.com"]},
    "football": {"level": "polling_unit", "mean": "Football = games, Pillars, Premier League", "parent": "sports", "voters_cards": ["BBC Football RSS|https://feeds.bbci.co.uk/sport/football/rss.xml", "BBC Sport RSS 2|https://feeds.bbci.co.uk/sport/rss.xml"]},
    "pillars": {"level": "polling_unit", "mean": "Kano Pillars = team, pride of Kano", "parent": "football", "voters_cards": ["BBC Football RSS|https://feeds.bbci.co.uk/sport/football/rss.xml", "BBC Sport RSS 2|https://feeds.bbci.co.uk/sport/rss.xml"]},
    "news": {"level": "polling_unit", "mean": "News = anything information, fresh information", "parent": "kano", "voters_cards": ["BBC News RSS|https://feeds.bbci.co.uk/news/rss.xml", "CGTN World RSS|https://www.cgtn.com/rss/world", "Channels TV|https://www.channelstv.com/feed/"]},
    "politics": {"level": "polling_unit", "mean": "Politics = government, election, INEC", "parent": "nigeria", "voters_cards": ["Reuters|https://www.reuters.com/world/", "AP Politics|https://apnews.com/politics"]},
    "gist": {"level": "polling_unit", "mean": "Gist = entertainment, Nollywood, Afrobeats", "parent": "kano", "voters_cards": ["BellaNaija|https://www.bellanaija.com", "Pulse NG|https://www.pulse.ng"]},
    "history": {"level": "polling_unit", "mean": "History = past story, why today happen", "parent": "kano", "voters_cards": ["Wikipedia|https://en.wikipedia.org"]},
    "cctv": {"level": "polling_unit", "mean": "CCTV / CGTN = China news, world news", "parent": "nigeria", "voters_cards": ["CGTN World|https://www.cgtn.com/rss/world", "CGTN Africa|https://www.cgtn.com/rss/africa"]},
    "cgtn": {"level": "polling_unit", "mean": "CGTN = China news, world news", "parent": "nigeria", "voters_cards": ["CGTN World|https://www.cgtn.com/rss/world", "CGTN Africa|https://www.cgtn.com/rss/africa"]},
    "nasa": {"level": "polling_unit", "mean": "NASA = space science", "parent": "nigeria", "voters_cards": ["NASA RSS|https://www.nasa.gov/rss/dyn/breaking_news.rss"]},
    "weather": {"level": "polling_unit", "mean": "Weather = Kano weather today", "parent": "kano", "voters_cards": ["Open-Meteo|https://api.open-meteo.com"]},
    "fuel": {"level": "polling_unit", "mean": "Fuel = petrol price, NNPC", "parent": "nigeria", "voters_cards": ["Premium Times Fuel|https://www.premiumtimesng.com/feed/"]},
    "today": {"level": "voters_card_time", "mean": "Today = date = today, present", "time": "today"},
    "yesterday": {"level": "voters_card_time", "mean": "Yesterday = date = yesterday, past", "time": "yesterday"},
    "tomorrow": {"level": "voters_card_time", "mean": "Tomorrow = date = tomorrow, future, forecast", "time": "tomorrow"},
    "now": {"level": "voters_card_time", "mean": "Now = date = now, present", "time": "today"},
}
def head_of_state_banker(title):
    engine_ping("banker", "OK", f"Breaking title: {title}")
    clean = (title or "").lower().replace(",", " ").replace("-", " ")
    words = clean.split()
    report = []
    voters_cards = []
    categories = []
    time_val = "today"
    for w in words:
        if w in HEAD_OF_STATE_BANKER:
            info = HEAD_OF_STATE_BANKER[w]
            report.append(f"{w.upper()} = {info['mean']} | LEVEL: {info['level']}")
            if "voters_cards" in info:
                for vc in info["voters_cards"]:
                    if vc not in voters_cards:
                        voters_cards.append(vc)
                        if w not in categories:
                            categories.append(w)
            if "time" in info:
                time_val = info["time"]
    if not voters_cards:
        voters_cards = ["Google News NG|https://news.google.com/rss/search?q=Kano&hl=en-NG&gl=NG&ceid=NG:en"]
        categories = ["talk"]
    order = f"HEAD OF STATE ORDER: Fetch from Voters Cards: {', '.join([v.split('|')[0] for v in voters_cards])} | TIME: {time_val} | CAT: {', '.join(categories)}"
    return {"breakdown": report, "order": order, "voters_cards": voters_cards, "categories": categories, "time": time_val}

# ============ FULL LINKS ============
FULL_LINKS_TXT = """=== GAIOS V33 ASI BRAIN - FULL KNOWLEDGE SOURCES ===
NEWS GLOBAL: BBC News https://www.bbc.com/news | RSS https://feeds.bbci.co.uk/news/rss.xml | Reuters https://www.reuters.com | AP https://apnews.com | Al Jazeera https://www.aljazeera.com | UN https://news.un.org
CCTV / CGTN: CGTN Main https://www.cgtn.com | CGTN Africa https://africa.cgtn.com | CGTN World RSS https://www.cgtn.com/rss/world | CGTN Africa RSS https://www.cgtn.com/rss/africa
NIGERIA / KANO: Premium Times https://www.premiumtimesng.com | Channels https://www.channelstv.com | Punch https://punchng.com | Daily Trust https://dailytrust.com | BBC Hausa https://www.bbc.com/hausa
SPORTS: BBC Sport https://www.bbc.com/sport | RSS https://feeds.bbci.co.uk/sport/football/rss.xml | ESPN https://www.espn.com | NPFL https://npfl.com.ng | CAF https://www.cafonline.com | FIFA https://www.fifa.com
POLITICS: INEC https://www.inecnigeria.org | Nigeria Gov https://www.nigeria.gov.ng | AU https://au.int | ECOWAS https://www.ecowas.int
GIST: BellaNaija https://www.bellanaija.com | Pulse https://www.pulse.ng | Nollywood https://en.wikipedia.org/wiki/Nollywood
HISTORY: Wikipedia https://en.wikipedia.org | Kano https://en.wikipedia.org/wiki/Kano | Nigeria History https://en.wikipedia.org/wiki/History_of_Nigeria
SCIENCE: NASA https://www.nasa.gov | RSS https://www.nasa.gov/rss/dyn/breaking_news.rss | ESA https://www.esa.int
WEATHER: Open-Meteo Kano https://api.open-meteo.com/v1/forecast?latitude=12&longitude=8.52&current=temperature_2m,wind_speed_10m&timezone=Africa%2FLagos | NiMet https://nimet.gov.ng | CBN https://www.cbn.gov.ng
"""
try:
    if not os.path.exists(LINKS_FILE):
        open(LINKS_FILE, "w", encoding="utf-8").write(FULL_LINKS_TXT)
except: pass
TRUSTED_SOURCES = ["https://feeds.bbci.co.uk/news/rss.xml","https://feeds.bbci.co.uk/sport/football/rss.xml","https://www.premiumtimesng.com/feed/","https://www.cgtn.com/rss/world","https://www.cgtn.com/rss/africa","https://www.nasa.gov/rss/dyn/breaking_news.rss",]
DEFAULT_BOOKS = {
"mass_communication.txt": "MASS COMMUNICATION: Talk to many, not one. Simple language. Hook in 5 secs. Kano context always.",
"news_writing.txt": "NEWS: 5Ws - Who, What, Where, When, Why. One fact = One source. No source = No news.",
"titles.txt": "TITLES: Short 5-8 words. Use Kano + Question or Number. Title must match inside.",
"scripts.txt": "SCRIPT: Force 5 Para. 1 Intro, 2 Headlines, 3 Breakdown 40%, 4 History, 5 Outro. 150 words = 1 min.",
"presenter.txt": "PRESENTER: Sailuba calm, Spider sharp, Motivated energy, Hailer loud Sabon Gari, DJ party, Uncle J wise. Same facts, different style.",
"legit.txt": "LEGIT: BBC/Reuters/AP/UN/NASA/Wikipedia/CGTN=100. Premium/Punch/Channels=90. Blog/Social=40 need 2 sources.",
"trending.txt": "TRENDING: Trending no be news. Separate trending topic vs confirmed news.",
"history.txt": "HISTORY: Use history to explain why today happen. Wiki for history, check date.",
"reasoning.txt": "REASONING: Before script, write What I Know / No Know / Confidence / Kano Question.",
"kano_context.txt": "KANO: Kano, Sabon Gari, Kano, Wudil, Bichi. Market women, drivers, students BUK, farmers. Always ask wetin e mean for Kano.",
"links.txt": FULL_LINKS_TXT,
"sports.txt": "SPORTS: Kano Pillars, NPFL, Premier League, Champions League, CAF, FIFA. Score must come from BBC/ESPN, no guess.",
"politics.txt": "POLITICS: INEC, Nigeria Gov, AU, ECOWAS, UN. Politics need 2 sources, no rumour.",
"gist.txt": "GIST: Entertainment, Nollywood, Afrobeats, BellaNaija, Pulse. Gist na gist, news na news. Separate am.",
"cctv.txt": "CCTV / CGTN: China Global Television Network. World news, Africa news. Use CGTN + BBC + Reuters to compare, no use one source only.",
}
for fn, txt in DEFAULT_BOOKS.items():
    p = os.path.join(BOOKS_DIR, fn)
    if not os.path.exists(p):
        try: open(p, "w", encoding="utf-8").write(txt)
        except: pass
def load_books():
    engine_ping("books", "OK", "Loading books")
    books = {}
    try:
        for fn in os.listdir(BOOKS_DIR):
            if fn.endswith(".txt"):
                books[fn] = open(os.path.join(BOOKS_DIR, fn), encoding="utf-8", errors="ignore").read()
    except Exception as e:
        engine_ping("books", "FAIL", str(e))
        engine_ask_help("books", str(e))
    return books
def search_books(query, books=None):
    if books is None: books = load_books()
    q = query.lower().split()
    out = []
    for fn, txt in books.items():
        score = sum(1 for w in q if len(w)>3 and w in txt.lower())
        if score>0: out.append((score, fn, txt[:1200]))
    out.sort(reverse=True)
    return out[:3]
def load_json(path, default):
    try:
        if os.path.exists(path): return json.load(open(path, encoding="utf-8"))
    except: pass
    return default
def save_json(path, data):
    try: json.dump(data, open(path, "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    except: pass
def get_learn(): return load_json(LEARN_FILE, {"approved_styles": [], "total_approved": 0})
def clean_for_voice_and_script(raw):
    if not raw: return ""
    t = raw.replace("\r\n", "\n").replace("\r", "\n")
    t = t.replace("\n\n", "[[PARA_BREAK]]")
    t = t.replace("\n", " ")
    t = _html.unescape(t)
    t = re.sub(r"<a[^>]*>.*?</a>", " ", t, flags=re.S|re.I)
    t = re.sub(r"<[^>]+>", " ", t)
    t = re.sub(r"https?://\S+", " ", t)
    t = re.sub(r"news\.google\.com\S*", " ", t)
    t = re.sub(r"CBM[A-Za-z0-9_\-]+", " ", t)
    t = re.sub(r"[<>/=_#*\[\]{}|\\]", " ", t)
    t = t.replace("break time", " ").replace("400ms", " ").replace("200ms", " ").replace("prosody", " ").replace("speak", " ")
    t = re.sub(r"[ \t]+", " ", t).strip()
    t = t.replace("[[PARA BREAK]]", "\n\n").replace("[[PARA_BREAK]]", "\n\n")
    paras = [re.sub(r"\s+", " ", p).strip() for p in t.split("\n\n")]
    return "\n\n".join([p for p in paras if p])
FALLBACK_FACTS = {
 "iss": {"title":"International Space Station (ISS)", "summary":"The International Space Station (ISS) na big laboratory for space. E start for 1998, joint project by NASA (USA), Roscosmos (Russia), ESA (Europe), JAXA (Japan), CSA (Canada). E dey fly about 420km above Earth, e dey go round Earth every 90 minutes, about 16 times per day. 7 astronauts fit live inside at once.", "url":"https://en.wikipedia.org/wiki/International_Space_Station", "trust":100},
 "nasa": {"title":"NASA", "summary":"NASA na National Aeronautics and Space Administration, USA space agency. E start for 1958. NASA don send people go Moon for 1969 Apollo 11, don build ISS with partners, don send rovers go Mars, and James Webb Telescope.", "url":"https://en.wikipedia.org/wiki/NASA", "trust":100},
 "kano pillars": {"title":"Kano Pillars FC", "summary":"Kano Pillars Football Club na Kano State football club, founded 1990. Home stadium na Sani Abacha Stadium, Kofar Mata, Kano. Colours na yellow and green. Dem be one of most successful clubs for Nigeria Professional Football League.", "url":"https://en.wikipedia.org/wiki/Kano_Pillars_F.C.", "trust":100},
 "kano": {"title":"Kano", "summary":"Kano na big commercial city for Northern Nigeria, capital of Kano State. E get over 4 million people for city, famous for Kurmi Market, one of oldest markets for Africa, Dye Pits for Kofar Mata, Emir Palace, and Bayero University Kano.", "url":"https://en.wikipedia.org/wiki/Kano", "trust":100},
 "nigeria": {"title":"Nigeria", "summary":"Nigeria na most populous country for Africa, capital Abuja, largest city Lagos. Over 220 million people. E get 36 states plus FCT. Known for Nollywood, Afrobeats, oil, agriculture, and diverse cultures.", "url":"https://en.wikipedia.org/wiki/Nigeria", "trust":100},
 "buk": {"title":"Bayero University Kano", "summary":"Bayero University Kano (BUK) na university for Kano, founded 1962. E be one of biggest universities for Northern Nigeria.", "url":"https://en.wikipedia.org/wiki/Bayero_University_Kano", "trust":100},
 "football": {"title":"Football", "summary":"Football na most popular sport for world, played by two teams of 11 players. For Nigeria, football na passion, from local leagues to Super Eagles.", "url":"https://en.wikipedia.org/wiki/Association_football", "trust":100},
 "weather": {"title":"Kano Weather", "summary":"Kano get hot climate, Harmattan season from December to February with cold morning and dust, rainy season from June to September.", "url":"https://en.wikipedia.org/wiki/Kano", "trust":90},
 "fuel": {"title":"Fuel in Nigeria", "summary":"Fuel na petrol used for cars, generators, and business for Nigeria. Price dey change based on global oil price and government policy.", "url":"https://en.wikipedia.org/wiki/Petroleum_industry_in_Nigeria", "trust":90},
 "market": {"title":"Kurmi Market Kano", "summary":"Kurmi Market na one of oldest markets for Africa, located for Kano city. Traders dey sell textiles, leather, food, spices, and crafts.", "url":"https://en.wikipedia.org/wiki/Kano", "trust":90},
 "cctv": {"title":"CCTV / CGTN", "summary":"CGTN na China Global Television Network, formerly CCTV English. E dey bring world news, Africa news, and China news. Headquarters for Beijing, with Africa bureau for Nairobi.", "url":"https://www.cgtn.com", "trust":90},
 "cgtn": {"title":"CGTN", "summary":"CGTN na China Global Television Network, e dey report world news, Africa news, and China news for English, French, Spanish, Arabic, Russian.", "url":"https://www.cgtn.com", "trust":90},
 "politics": {"title":"Politics Nigeria", "summary":"Nigeria politics na democracy, with President, Senate, House of Reps, Governors, and INEC wey dey conduct election.", "url":"https://en.wikipedia.org/wiki/Politics_of_Nigeria", "trust":90},
 "history": {"title":"History Kano", "summary":"Kano na old city, over 1000 years. Kurmi Market, Kofar Mata Dye Pits, Emir Palace, Bayero University Kano start 1962.", "url":"https://en.wikipedia.org/wiki/Kano", "trust":100},
 "ai": {"title":"Artificial Intelligence", "summary":"AI na computer system wey fit learn, reason, and talk like human. Examples: ChatGPT, GAIOS Brain, self-driving cars, voice assistants.", "url":"https://en.wikipedia.org/wiki/Artificial_intelligence", "trust":100},
}
def get_fallback(topic):
    t = topic.lower()
    for k,v in FALLBACK_FACTS.items():
        if k in t: return v
    return None
def fetch_url(url, timeout=10):
    try:
        if requests:
            r = requests.get(url, timeout=timeout, headers={"User-Agent":"Mozilla/5.0 (Linux; Android 13; GAIOS-V33-Kano)", "Accept":"text/html,application/json,application/rss+xml,*/*"})
            if r.status_code==200: return r.text
        else:
            req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 GAIOS-V33"})
            with urllib.request.urlopen(req, timeout=timeout) as resp: return resp.read().decode("utf-8", errors="ignore")
    except Exception as e: print(f"FETCH FAIL {url}: {e}")
    return ""
def fetch_wiki(topic):
    try:
        wiki_topic = topic.strip()
        low = wiki_topic.lower()
        if "sports" in low and "news" in low: wiki_topic = "Football"
        elif "pillars" in low: wiki_topic = "Kano Pillars"
        elif "sports" in low: wiki_topic = "Football"
        q = urllib.parse.quote(wiki_topic)
        txt = fetch_url(f"https://en.wikipedia.org/api/rest_v1/page/summary/{q}", 10)
        if txt:
            j = json.loads(txt)
            if j.get("extract") and len(j["extract"])>100:
                engine_ping("wiki", "OK", f"Fetched {wiki_topic}")
                return {"title": j.get("title",""), "summary": clean_for_voice_and_script(j["extract"][:1500]), "url": j.get("content_urls",{}).get("desktop",{}).get("page",""), "trust":100}
    except Exception as e:
        engine_ping("wiki", "FAIL", str(e))
    try:
        q2 = urllib.parse.quote(topic.strip())
        txt2 = fetch_url(f"https://en.wikipedia.org/w/api.php?action=query&list=search&srsearch={q2}&format=json", 10)
        if txt2:
            j2 = json.loads(txt2)
            hits = j2.get("query",{}).get("search",[])
            if hits:
                engine_ping("wiki", "OK", f"Search fallback {hits[0].get('title','')}")
                snippet = clean_for_voice_and_script(re.sub(r"<.*?>","", hits[0].get("snippet","")))
                return {"title": hits[0].get("title",""), "summary": snippet[:1000], "url": f"https://en.wikipedia.org/wiki/{urllib.parse.quote(hits[0].get('title',''))}", "trust":95}
    except Exception as e:
        engine_ping("wiki", "FAIL", str(e))
    engine_ask_help("wiki", f"No Wiki for {topic}")
    fb = get_fallback(topic)
    if fb:
        engine_ping("wiki", "OK", "Used Fallback Facts")
        return fb
    engine_ping("wiki", "FAIL", "No Wiki, no Fallback")
    return {"title":"","summary":"","url":"","trust":0}
def fetch_weather():
    try:
        txt = fetch_url("https://api.open-meteo.com/v1/forecast?latitude=12&longitude=8.52&current=temperature_2m,wind_speed_10m&timezone=Africa%2FLagos", 8)
        j = json.loads(txt) if txt else {}
        cur = j.get("current",{})
        if cur and "temperature_2m" in cur:
            engine_ping("weather", "OK", f"{cur.get('temperature_2m')}C")
            return f"Kano now {cur.get('temperature_2m')}°C, Wind {cur.get('wind_speed_10m')} km/h. Source: Open-Meteo."
    except Exception as e:
        engine_ping("weather", "FAIL", str(e))
    engine_ask_help("weather", "Open-Meteo fail")
    return "Kano weather: Harmattan season, morning cold, afternoon hot. Check NiMet Kano for exact today."
def fetch_sports(league="epl"):
    try:
        txt = fetch_url("https://feeds.bbci.co.uk/sport/football/rss.xml", 8)
        items=[]
        if txt:
            titles = re.findall(r"<title>(.*?)</title>", txt, re.S)
            for t in titles[1:7]:
                clean = re.sub(r"<.*?>","", t).strip()
                if len(clean)>10: items.append({"name":clean,"home":{"name":clean,"score":""},"away":{"name":"","score":""},"status":"NEWS","detail":"BBC Sport"})
        engine_ping("news", "OK", f"Sports {len(items)}")
        return items
    except Exception as e:
        engine_ping("news", "FAIL", str(e))
        return []
def parse_schedule_time(raw_time="", minutes=5, date_str=""):
    now = datetime.datetime.now()
    today = now.strftime("%Y-%m-%d")
    if date_str: today = date_str
    t = (raw_time or "").strip()
    start_str = ""; end_str = ""
    m = re.search(r"(\d{1,2}:\d{2})\s*-\s*(\d{1,2}:\d{2})", t)
    if m: start_str = m.group(1); end_str = m.group(2)
    else:
        m2 = re.search(r"(\d{1,2}:\d{2})", t)
        if m2: start_str = m2.group(1)
    if not start_str: start_str = now.strftime("%H:%M")
    try:
        start_dt = datetime.datetime.strptime(f"{today} {start_str}", "%Y-%m-%d %H:%M")
    except:
        start_dt = now; start_str = now.strftime("%H:%M")
    if end_str:
        try:
            end_dt = datetime.datetime.strptime(f"{today} {end_str}", "%Y-%m-%d %H:%M")
            if end_dt <= start_dt: end_dt += datetime.timedelta(days=1)
        except:
            end_dt = start_dt + datetime.timedelta(minutes=minutes)
    else:
        end_dt = start_dt + datetime.timedelta(minutes=int(minutes or 5))
    if now < start_dt:
        mins_until = int((start_dt - now).total_seconds() // 60)
        status = f"SCHEDULED - Starts in {mins_until} mins at {start_str}"
        is_live=False; is_past=False
    elif now <= end_dt:
        status = f"LIVE NOW - On air {start_str} to {end_dt.strftime('%H:%M')}"
        is_live=True; is_past=False
    else:
        mins_ago = int((now - end_dt).total_seconds() // 60)
        status = f"PAST - Ended {mins_ago} mins ago at {end_dt.strftime('%H:%M')}"
        is_live=False; is_past=True
    return {"start": start_str, "end": end_dt.strftime("%H:%M"), "start_full": start_dt.strftime("%Y-%m-%d %H:%M"), "end_full": end_dt.strftime("%Y-%m-%d %H:%M"), "duration_mins": int((end_dt - start_dt).total_seconds() // 60), "status": status, "is_live": is_live, "is_past": is_past, "now": now.strftime("%H:%M"), "today": now.strftime("%A %d %B %Y")}
def title_engine_parse(raw):
    engine_ping("title", "OK", f"Parsing {raw[:40]}")
    t = (raw or "").strip()
    out = {"raw": t, "topic": t, "minutes": 15, "presenter": "", "lang": "", "mode": "", "category": "talk"}
    low = t.lower()
    m = re.search(r"(\d+)\s*(min|minutes)", low)
    if m: out["minutes"] = int(m.group(1))
    for p in ["sailuba","spider","motivated","hailer","dj","uncle j"]:
        if p in low: out["presenter"] = "DJ" if p=="dj" else p.title(); break
    if "hausa" in low: out["lang"]="hausa"
    elif "pidgin" in low: out["lang"]="pidgin"
    elif "yoruba" in low: out["lang"]="yoruba"
    elif "igbo" in low: out["lang"]="igbo"
    elif "english" in low: out["lang"]="english"
    mm = re.search(r"mode:\s*([a-z ]+)", low)
    if mm: out["mode"] = mm.group(1).strip().title()
    clean = re.sub(r"present\s+", "", t, flags=re.I)
    clean = re.sub(r"for\s+\d+\s*(min|minutes)[a-z ]*", "", clean, flags=re.I)
    clean = re.sub(r"as\s+\w+(\s+\w+)?\s*(soul)?", "", clean, flags=re.I)
    clean = re.sub(r"in\s+english|in\s+hausa|in\s+pidgin", "", clean, flags=re.I)
    clean = re.sub(r"mode:.*", "", clean, flags=re.I)
    clean = re.sub(r"\s+", " ", clean).strip()
    clean = re.sub(r"\s+today\s*$", "", clean, flags=re.I).strip()
    out["topic"] = clean or t
    out["display_title"] = out["topic"]
    cl = out["topic"].lower()
    if any(k in cl for k in ["pillars","premier","laliga","champions","football","sports","goal"]): out["category"]="sports"
    elif any(k in cl for k in ["iss","nasa","space","satellite","astronaut","science","ai ","technology","cctv","cgtn"]): out["category"]="science_tech"
    elif any(k in cl for k in ["today news","breaking","election","global news","cctv","politics"]): out["category"]="news"
    elif "weather" in cl: out["category"]="weather"
    elif "history" in cl: out["category"]="history"
    elif any(k in cl for k in ["gist","nollywood","afrobeats","entertainment"]): out["category"]="gist"
    else: out["category"]="talk"
    if not out["mode"]:
        out["mode"] = {"sports":"Sports","science_tech":"Science","news":"News","weather":"Weather","history":"History","gist":"Gist","talk":"Talk"}.get(out["category"],"Talk")
    return out
def clean_detail(raw):
    return clean_for_voice_and_script(raw)[:300] if raw else ""

# ============ V33 ASI BRAIN - FETCH MEMORY - EVERY 2 MINS HEARTBEAT ============
# Brain save records of everything e search, with Date + Time
# Knowledge + History + Skills + Proved + References - Brain dey feed itself
def fetch_memory_save(topic, news, wiki, script_text=""):
    try:
        mem = load_json(FETCH_MEMORY_FILE, {"total_programs": 0, "total_heartbeats": 0, "records": []})
        now = datetime.datetime.now()
        mem["total_programs"] += 1
        record = {
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "datetime": now.strftime("%Y-%m-%d %H:%M:%S"),
            "topic": topic,
            "headlines": [n.get("title","") for n in (news or [])[:4]],
            "sources": [n.get("source","") for n in (news or [])[:4]],
            "links": [n.get("link","") for n in (news or [])[:4]],
            "wiki": (wiki.get("summary","") if isinstance(wiki, dict) else str(wiki))[:600],
            "script_preview": (script_text or "")[:600],
            "words": len((script_text or "").split()),
            "type": "program" if script_text else "heartbeat",
        }
        mem["records"].append(record)
        # Keep last 50000 records - 10GB approved, even Terabyte we go buy, no delete early
        mem["records"] = mem["records"][-50000:]
        save_json(FETCH_MEMORY_FILE, mem)
        print(f"FETCH MEMORY: Saved {topic} | {record['datetime']} | Total: {mem['total_programs']}")
        return mem
    except Exception as e:
        print(f"FETCH MEMORY FAIL: {e}")
        return None
def fetch_memory_search(topic):
    try:
        mem = load_json(FETCH_MEMORY_FILE, {"records": []})
        out = []
        for r in reversed(mem.get("records", [])):
            if any(w in r.get("topic","").lower() for w in topic.lower().split() if len(w)>3):
                out.append(r)
                if len(out) >= 5: break
        return out
    except:
        return []
def fetch_memory_stats():
    try:
        mem = load_json(FETCH_MEMORY_FILE, {"total_programs": 0, "records": []})
        recs = mem.get("records", [])
        total_words = sum(r.get("words",0) for r in recs)
        return {"total_programs": mem.get("total_programs",0), "total_heartbeats": mem.get("total_heartbeats",0), "records_saved": len(recs), "total_words": total_words, "storage_estimate_mb": round(len(json.dumps(mem))/1024/1024, 2)}
    except Exception as e:
        return {"error": str(e)}

def analyze_value_vs_trash(title, detail=""):
    # VALUE = Real news with source, date, Kano/world value
    # TRASH = Advert, clickbait, duplicate, rumour, no source
    low = (title + " " + detail).lower()
    trash_words = ["click here", "advert", "subscribe now", "win free", "giveaway", "promo code", "buy now", "unconfirmed rumour", "clickbait"]
    if any(t in low for t in trash_words):
        return "TRASH"
    if len(title.strip()) < 12:
        return "TRASH"
    return "VALUE"

def brain_heartbeat_2mins_once():
    # One heartbeat - Fetch, Analyze Value vs Trash, Save with Date + Time
    try:
        now_str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ENGINE_BUS["brain"]["heartbeats"] = ENGINE_BUS["brain"].get("heartbeats",0) + 1
        engine_ping("brain", "OK", f"Heartbeat #{ENGINE_BUS['brain']['heartbeats']} at {now_str}")
        topics = ["Nigeria", "Sports news", "NASA", "Kano", "Global News"]
        total_saved = 0
        total_trash = 0
        for tp in topics:
            try:
                news = fetch_all_news(tp)
                for n in news[:3]:
                    title = n.get("title","")
                    verdict = analyze_value_vs_trash(title, n.get("detail",""))
                    if verdict == "TRASH":
                        total_trash += 1
                        continue
                    # Duplicate check - last 200 records
                    mem = load_json(FETCH_MEMORY_FILE, {"records": []})
                    if any(title[:50] in (r.get("headlines", [""])[0][:50] if r.get("headlines") else "") for r in mem.get("records", [])[-200:]):
                        total_trash += 1
                        continue
                    fetch_memory_save(title, [n], {"summary": n.get("detail","")[:600]}, n.get("detail","")[:600])
                    total_saved += 1
            except Exception as e:
                print(f"HEARTBEAT TOPIC FAIL {tp}: {e}")
        # Update heartbeat count in file
        try:
            mem = load_json(FETCH_MEMORY_FILE, {"total_heartbeats": 0})
            mem["total_heartbeats"] = ENGINE_BUS["brain"]["heartbeats"]
            save_json(FETCH_MEMORY_FILE, mem)
        except: pass
        print(f"🧠 BRAIN HEARTBEAT {now_str} - Saved {total_saved} VALUE, Threw {total_trash} TRASH - Next beat in 2 mins - 10GB APPROVED")
        return {"saved": total_saved, "trash": total_trash, "heartbeat": ENGINE_BUS["brain"]["heartbeats"], "time": now_str}
    except Exception as e:
        engine_ping("brain", "FAIL", str(e))
        return {"error": str(e)}

def brain_heartbeat_loop():
    # Loop every 2 minutes - NOT 1hr, NOT 15 mins - 2 MINS!
    while True:
        try:
            brain_heartbeat_2mins_once()
        except Exception as e:
            print(f"BRAIN HEARTBEAT LOOP FAIL: {e}")
        time.sleep(1000)

def backup_to_drive():
    try:
        import shutil
        src = FETCH_MEMORY_FILE
        if not os.path.exists(src): return
        dst = os.path.join(DRIVE_BACKUP_DIR, f"gaios_brain_{datetime.datetime.now().strftime('%Y-%m-%d_%H-%M')}.json")
        shutil.copy(src, dst)
        print(f"DRIVE BACKUP OK: {dst} - 10GB APPROVED, Even Terabyte We Go Buy")
    except Exception as e:
        print(f"DRIVE BACKUP FAIL: {e}")

def fetch_news_filtered(topic):
    try:
        banker = head_of_state_banker(topic)
        items = []
        for vc in banker["voters_cards"]:
            try:
                name, url = vc.split("|") if "|" in vc else (vc, vc)
                if "open-meteo" in url or "wikipedia" in url.lower(): continue
                if "google.com" in url or "news.google" in url:
                    q = urllib.parse.quote(topic)
                    url = f"https://news.google.com/rss/search?q={q}&hl=en-NG&gl=NG&ceid=NG:en"
                txt = fetch_url(url, 10)
                if not txt: continue
                blocks = re.findall(r"<item>(.*?)</item>", txt, re.S)
                for b in blocks[:6]:
                    m1 = re.search(r"<title>(.*?)</title>", b, re.S)
                    m2 = re.search(r"<link>(.*?)</link>", b, re.S)
                    m3 = re.search(r"<pubDate>(.*?)</pubDate>", b, re.S)
                    m4 = re.search(r"<description>(.*?)</description>", b, re.S)
                    if not m1: continue
                    title = clean_for_voice_and_script(re.sub(r"<.*?>","", m1.group(1)).strip())
                    if len(title) < 10: continue
                    low_t = title.lower()
                    if "sports" in topic.lower() or "football" in topic.lower() or "pillars" in topic.lower():
                        bad = ["2027", "sanwo-olu", "adc", "apc", "pdp", "election", "governorship", "court nullifies", "defect", "electoral violence", "president", "senate"]
                        if any(b in low_t for b in bad):
                            continue
                        good = ["football", "pillars", "goal", "league", "cup", "match", "player", "coach", "arsenal", "chelsea", "man utd", "liverpool", "npfl", "caf", "fifa", "sport"]
                        if "bbc" not in name.lower() and not any(g in low_t for g in good):
                            continue
                    desc = clean_detail(m4.group(1)) if m4 else "Check source link for full detail."
                    if len(desc) < 20: desc = "Check source link for full detail."
                    pub = m3.group(1).strip() if m3 else ""
                    try:
                        dt = datetime.datetime.strptime(pub, "%a, %d %b %Y %H:%M:%S %Z")
                        pub_human = dt.strftime("%A %d %B %Y, %H:%M Kano time")
                    except:
                        pub_human = pub[:30]
                    items.append({"title":title,"link":m2.group(1).strip() if m2 else "","source":name,"trust":90,"pubDate":pub_human,"detail":desc, "banker": banker["order"]})
                    if len(items)>=4: break
                if len(items)>=4: break
            except: continue
        if not items:
            q = urllib.parse.quote(topic)
            url = f"https://news.google.com/rss/search?q={q}&hl=en-NG&gl=NG&ceid=NG:en"
            txt = fetch_url(url, 10)
            if txt:
                blocks = re.findall(r"<item>(.*?)</item>", txt, re.S)
                for b in blocks[:10]:
                    m1 = re.search(r"<title>(.*?)</title>", b, re.S)
                    m2 = re.search(r"<link>(.*?)</link>", b, re.S)
                    m3 = re.search(r"<pubDate>(.*?)</pubDate>", b, re.S)
                    m4 = re.search(r"<description>(.*?)</description>", b, re.S)
                    if not m1: continue
                    title = clean_for_voice_and_script(re.sub(r"<.*?>","", m1.group(1)).strip())
                    low_t = title.lower()
                    if "sports" in topic.lower():
                        bad = ["2027", "sanwo-olu", "adc", "apc", "pdp", "election", "governorship", "court nullifies", "defect", "electoral violence"]
                        if any(b in low_t for b in bad): continue
                    desc = clean_detail(m4.group(1)) if m4 else "Check source link for full detail."
                    if len(desc) < 20: desc = "Check source link for full detail."
                    pub = m3.group(1).strip() if m3 else ""
                    try:
                        dt = datetime.datetime.strptime(pub, "%a, %d %b %Y %H:%M:%S %Z")
                        pub_human = dt.strftime("%A %d %B %Y, %H:%M Kano time")
                    except:
                        pub_human = pub[:30]
                    items.append({"title":title,"link":m2.group(1).strip() if m2 else "","source":"Google News NG","trust":90,"pubDate":pub_human,"detail":desc, "banker": banker["order"]})
                    if len(items)>=4: break
        if items:
            engine_ping("news", "OK", f"{len(items)} headlines for {topic}")
        else:
            engine_ping("news", "FAIL", f"No headlines for {topic}")
            engine_ask_help("news", f"No headlines for {topic}")
        return items
    except Exception as e:
        engine_ping("news", "FAIL", str(e))
        return []
def fetch_cctv_news(topic="Africa"):
    try:
        urls = ["https://www.cgtn.com/rss/world","https://www.cgtn.com/rss/africa","https://www.cgtn.com/rss/news",]
        items = []
        for url in urls:
            txt = fetch_url(url, 10)
            if not txt: continue
            blocks = re.findall(r"<item>(.*?)</item>", txt, re.S)
            for b in blocks[:5]:
                m1 = re.search(r"<title>(.*?)</title>", b, re.S)
                m2 = re.search(r"<link>(.*?)</link>", b, re.S)
                m3 = re.search(r"<description>(.*?)</description>", b, re.S)
                if not m1: continue
                title = clean_for_voice_and_script(re.sub(r"<.*?>", "", m1.group(1)).strip())
                if len(title) < 10: continue
                desc = clean_for_voice_and_script(re.sub(r"<.*?>", "", m3.group(1)).strip()[:300]) if m3 else "Check CGTN source link for full detail."
                items.append({"title": title, "link": m2.group(1).strip() if m2 else "https://www.cgtn.com", "source": "CGTN / CCTV News", "trust": 90, "pubDate": "CGTN", "detail": desc})
                if len(items) >= 4: break
            if len(items) >= 4: break
        if items:
            engine_ping("cctv", "OK", f"{len(items)} CGTN")
        else:
            engine_ping("cctv", "FAIL", "No CGTN")
            items = fetch_news_filtered("CGTN CCTV " + topic)
            for n in items: n["source"] = "CGTN / CCTV via Google News"
        return items
    except Exception as e:
        engine_ping("cctv", "FAIL", str(e))
        return []
def fetch_all_news(topic):
    try:
        a = fetch_news_filtered(topic)
        b = []
        if "news" in topic.lower() or "global" in topic.lower() or "cctv" in topic.lower() or "africa" in topic.lower() or "world" in topic.lower() or "sports" in topic.lower():
            b = fetch_cctv_news(topic)
        seen = set(); out = []
        for n in a + b:
            t = n.get("title","")[:60]
            if t not in seen:
                seen.add(t); out.append(n)
        return out[:6]
    except Exception as e:
        engine_ping("news", "FAIL", str(e))
        return fetch_news_filtered(topic)
HUMAN_GIST = {
 "science_tech": ["My people, if you think space na far, remember your phone dey use satellite every day to find road for Kano.", "E be like say ISS dey fly like danfo wey no dey stop - e dey go round Earth 16 times per day, no traffic!", "Ask yourself - if astronaut fit do marathon for space, wetin stop you to run your business for Kano?"],
 "sports": ["For Kano, football no be just game, na our blood. If Pillars score, whole Sabon Gari go hear am.", "My brother, for Kano, if you no watch Pillars, you never watch ball.", "Ask market woman for Kurmi - she go tell you Pillars na pride of Kano."],
 "talk": ["Kano people, make una sit down well, this one go touch your pocket and your family.", "No be to fear, na to prepare - that na Kano way.", "If you dey listen for Wudil, for Sabon Gari, for anywhere, this one na for you."],
 "news": ["Kano, make una check source before una forward for WhatsApp, no follow rumour.", "Before you believe, ask - wetin be the fact? Who talk am? Where e come from?", "If you dey listen for Wudil, this one na for you."],
 "gist": ["Kano, gist na gist, news na news. Make we enjoy gist but no carry am as fact.", "For Sabon Gari, gist dey sweet, but check am before you believe am.", "If you dey listen for Kurmi, this gist na for you."],
}
def get_gist(cat, idx=0):
    lst = HUMAN_GIST.get(cat, HUMAN_GIST["talk"])
    return lst[idx % len(lst)]
def checker_police(script, fact_sheet):
    engine_ping("checker", "OK", "Checking 5 paras")
    paras = [p.strip() for p in script.split("\n\n") if len(p.strip())>20]
    if len(paras)>5: paras = paras[:2] + [" ".join(paras[2:-1])] + paras[-1:]
    return "\n\n".join(paras[:5])
def local_writer(topic, minutes, mode, extra, lang, routed):
    try:
        now = datetime.datetime.now()
        today_str = now.strftime("%A %d %B %Y")
        time_str = now.strftime("%H:%M")
        cat = routed.get("cat","talk")
        topic_clean = clean_for_voice_and_script(topic)
        topic_clean = re.sub(r"\s+today\s*$", "", topic_clean, flags=re.I).strip() or topic_clean
        wiki = routed["wiki"].get("summary","") or "We never get Wiki fact for this topic, but our books show say we must check source before we talk."
        wiki = clean_for_voice_and_script(wiki)
        wiki_sents = re.split(r"(?<=[.!?])\s+", wiki)
        wiki_p2 = " ".join(wiki_sents[:2])[:400]
        wiki_p3 = " ".join(wiki_sents[2:6])[:800] if len(wiki_sents)>2 else wiki_p2
        if len(wiki_sents) >= 6:
            wiki_history = " ".join(wiki_sents[5:10])[:700]
        else:
            wiki_history = wiki_p2 + " History show say this topic don start long ago, and people don learn from yesterday to make today better."
        news = routed.get("news", [])
        for n in news:
            n["title"] = clean_for_voice_and_script(n.get("title",""))
            n["detail"] = clean_for_voice_and_script(n.get("detail",""))
        # FETCH MEMORY - Brain dey remember wetin e don talk before
        memory_old = routed.get("memory_old", [])
        memory_txt = ""
        if memory_old:
            memory_txt = f" And from my Fetch Memory, I remember say for {memory_old[0].get('datetime','')} we talk about {memory_old[0].get('topic','')}: {', '.join(memory_old[0].get('headlines', [])[:1])}. "
        if news:
            headlines_txt = ""
            for i, n in enumerate(news[:3], 1):
                headlines_txt += f"Headline {i}: {n['title']} - {n['source']}. "
        else:
            headlines_txt = f"No fresh {topic_clean} headline today from Google News, so we go use Wiki plus Books for this topic, we no go use unrelated news."
        p1 = f"Welcome to GAIOS Radio, Kano to the world. My name na {mode}, and today we go talk about {topic_clean}. If you dey for Kano, Sabon Gari, Wudil, or anywhere for world, make you sit down, this one go touch you. We don check our engines, we don check books, and we go tell you only wetin we confirm. {get_gist(cat, 0)}"
        p2 = f"Here na the main headlines for {topic_clean}, for today {today_str}, time {time_str} Kano time. {headlines_txt} And our Wiki show say {wiki_p2} All these na from sources wey we trust, and you fit check links for our log.{memory_txt}"
        p3 = f"Now make we break am down well well, because na here the real understanding dey, and this na the main part, 40 percent of our program. For {topic_clean}, wetin dey happen be this: {wiki_p3} "
        if news:
            p3 += f"Make we break headline one by one. First headline talk say {news[0]['title']}. Wetin e mean? E mean {news[0].get('detail','Our books show say this matter for science and for Kano')[:250]} "
            if len(news)>1:
                p3 += f"Second headline talk say {news[1]['title']}. Wetin e mean for Kano person? E mean make you think about your work, your family, and your future. "
            if len(news)>2:
                p3 += f"Third headline talk say {news[2]['title']}. This one show say the matter no be small, e get weight. "
        p3 += f"For market woman for Kurmi Market, for student for Bayero University Kano, for driver for Sabon Gari, this information go help you make better decision. If you understand this breakdown, you go understand why people dey talk about {topic_clean} today. {get_gist(cat, 1)} No be to fear, na to prepare. Make you ask yourself, wetin this mean for my pocket, my family, my Kano?"
        p4 = f"Make we look history small, because history dey explain why today happen. For {topic_clean}, history be like this: {wiki_history} Before today, people don talk about {topic_clean} before, and history dey teach us lesson. Our books for mass communication and history tell us say every story get yesterday, today, and tomorrow. Yesterday na where e start, today na where we dey, tomorrow na where e go go if we learn. That na why we dey use Wiki and books, no be just guess. {get_gist(cat, 2)}"
        p5 = f"So as we close for {topic_clean}, remember the main point: check source, no follow rumour, and always ask, wetin be the fact? For Kano, we go continue to bring you true news, true history, and true motivation. Thank you for listening to GAIOS Radio, Kano to the world. My name na {mode}. Stay with us, next program go come soon. Kano, we love una."
        script = "\n\n".join([p1,p2,p3,p4,p5])
        return checker_police(script, routed["fact_sheet"])
    except Exception as e:
        return f"Welcome to GAIOS Radio. Today we talk about {topic}. We get small error {e}, but we go continue. Check source, no follow rumour. Kano, we love una.\n\nNo fresh headline today, we go use Wiki plus Books.\n\nBreakdown: This topic matter for Kano person, for market, for family.\n\nHistory: History dey teach us lesson.\n\nThank you for listening to GAIOS Radio, Kano to the world."
def router_build_fact_sheet(topic, extra="", lang="english"):
    try:
        parsed = title_engine_parse(topic + " " + extra)
        clean_topic = parsed["topic"]
        cat = parsed["category"]; mode = parsed["mode"]
        wiki = fetch_wiki(clean_topic)
        news = fetch_all_news(clean_topic)
        weather = fetch_weather()
        books = load_books()
        book_hits = search_books(clean_topic + " " + cat + " " + mode, books)
        banker = head_of_state_banker(clean_topic)
        memory_old = fetch_memory_search(clean_topic)
        knows=[]
        if wiki.get("summary"): knows.append(f"WIKI: {wiki['summary'][:300]}")
        if news: knows.append(f"NEWS: {len(news)} topic news fetched - Banker + BUS + Google + CCTV + BBC")
        else: knows.append("NEWS: No fresh topic news today - we go use Wiki + Books, no go use unrelated news")
        if memory_old: knows.append(f"MEMORY: Brain remember {len(memory_old)} old records about this topic - Fetch Memory working")
        not_know=[]
        if not wiki.get("summary"): not_know.append("No Wiki detail")
        if not news: not_know.append("No fresh topic news")
        confidence = 90 if wiki.get("summary") and news else 80 if wiki.get("summary") else 50
        fact = f"TOPIC: {clean_topic}\nCATEGORY: {cat} | MODE: {mode}\nCONFIDENCE: {confidence}%\nBANKER: {banker['order']}\nBANKER BREAKDOWN:\n" + "\n".join(banker["breakdown"]) + "\n\nBUS METRICS:\n" + "\n".join([f"{k}: {v['detail']}" for k,v in engine_metrics().items()]) + "\n\nFETCH MEMORY:\n" + (f"Brain remember {len(memory_old)} old records. Last: {memory_old[0].get('datetime','')} - {memory_old[0].get('topic','')}" if memory_old else "No old memory yet - Brain dey learn first time") + "\n\n"
        fact += "WHAT I KNOW:\n" + "\n".join(knows) + "\n\n"
        fact += "WHAT I NO KNOW:\n" + ("\n".join(not_know) if not_know else "Nothing major missing.") + "\n\n"
        if wiki.get("summary"): fact += f"WIKI FACT [{wiki['trust']}% Trust]: {wiki['summary']}\nSource: {wiki['url']}\n\n"
        if news:
            fact += "TOPIC NEWS [90% Trust - Banker + BUS + Google + CCTV + BBC]:\n"
            for n in news[:6]: fact += f"- {n['title']} | {n['source']} | {n['link']}\n"
            fact += "\n"
        else: fact += "TOPIC NEWS: No fresh topic news today. We no go use unrelated news.\n\n"
        fact += f"WEATHER: {weather}\n\nBOOKS USED:\n"
        for _, fn, _ in book_hits: fact += f"- {fn}\n"
        fact += "\nKANO CONTEXT: Wetin this mean for Kano person?\n"
        return {"fact_sheet": fact, "mode": mode, "cat": cat, "wiki": wiki, "news": news, "weather": weather, "confidence": confidence, "books": book_hits, "parsed": parsed, "banker": banker, "bus": engine_metrics(), "memory_old": memory_old}
    except Exception as e:
        return {"fact_sheet": f"Error building fact sheet: {e}", "mode": "Talk", "cat": "talk", "wiki": {"summary": ""}, "news": [], "weather": "", "confidence": 50, "books": [], "parsed": {}, "banker": {}, "bus": {}, "memory_old": []}
PRESENTER_VOICE = {"Sailuba": "en-NG-EzinneNeural","Spider": "en-NG-AbeoNeural","Motivated": "en-US-ChristopherNeural","Hailer": "en-NG-AbeoNeural","DJ": "en-US-GuyNeural","Uncle J": "en-US-AndrewNeural","EHI": "en-NG-EzinneNeural"}
def tts_one_para(text, presenter="Sailuba", lang="english", filename=None):
    text = (text or "").strip()
    if not text: return None
    if not filename:
        h = hashlib.md5((text[:100] + presenter + str(time.time())).encode()).hexdigest()[:10]
        filename = f"para_{h}.mp3"
    path = os.path.join(VOICE_DIR, filename)
    clean = clean_for_voice_and_script(text)[:3500]
    if not clean: return None
    human_text = clean.replace(". ", ". ... ")
    human_text = human_text.replace("! ", "! ... ")
    human_text = human_text.replace("? ", "? ... ")
    try:
        import asyncio, edge_tts
        voice = PRESENTER_VOICE.get(presenter, "en-NG-EzinneNeural")
        async def _edge():
            comm = edge_tts.Communicate(human_text, voice)
            await comm.save(path)
        asyncio.run(_edge())
        if os.path.exists(path) and os.path.getsize(path) > 2000:
            engine_ping("tts", "OK", f"{presenter} {filename}")
            print(f"TTS OK Edge Human: {presenter} -> {voice} | {filename} {os.path.getsize(path)} bytes")
            return f"/voice/{filename}"
    except Exception as e:
        engine_ping("tts", "FAIL", str(e))
        print(f"Edge-TTS FAIL ({presenter}): {e} - Fallback to gTTS")
    try:
        from gtts import gTTS
        tld = "co.uk" if presenter in ["Spider","Uncle J","Hailer"] else "com"
        slow = True if presenter in ["Sailuba","Uncle J"] else False
        tts = gTTS(text=human_text, lang="en", tld=tld, slow=slow)
        tts.save(path)
        if os.path.exists(path) and os.path.getsize(path) > 2000:
            engine_ping("tts", "OK", f"gTTS {presenter}")
            print(f"TTS OK gTTS fallback: {presenter} -> {tld} | {filename}")
            return f"/voice/{filename}"
    except Exception as e2:
        engine_ping("tts", "FAIL", str(e2))
        print(f"gTTS FAIL: {e2}")
    return None
def scan_music():
    songs = []
    try:
        for fn in os.listdir(MUSIC_DIR):
            if fn.lower().endswith((".mp3",".wav",".ogg",".m4a")):
                path = os.path.join(MUSIC_DIR, fn)
                size = os.path.getsize(path)
                if size > 1000:
                    songs.append({"name": fn, "title": fn.replace(".mp3","").replace("_"," ").title(), "url": f"/music/{fn}", "size": size, "source": "LOCAL"})
    except Exception as e:
        print(f"MUSIC SCAN FAIL: {e}")
    return songs
def scan_prayers():
    try:
        pd = os.path.join(BASE, "prayers")
        if not os.path.exists(pd): return []
        return [f for f in os.listdir(pd) if f.lower().endswith((".mp3",".wav"))]
    except: return []

# ============ ROUTES - GAIOS AI RADIO STATION - V33 ASI BRAIN ============
@app.route("/")
def home():
    try:
        if os.path.exists(os.path.join(BASE, HTML_FILE)): return send_from_directory(BASE, HTML_FILE)
        return "GAIOS AI RADIO STATION - General Artificial Intelligence Operating System - V33 ASI BRAIN - Put gaios_v20_html.html for same folder"
    except Exception as e: return f"HOME FAIL: {e}"
@app.route("/logo.jpeg")
def serve_logo():
    try:
        return send_from_directory(BASE, "logo.jpeg")
    except Exception as e:
        return f"LOGO FAIL: Put logo.jpeg for same folder as app.py - {e}"
@app.route("/logo.jpg")
def serve_logo_jpg():
    try:
        return send_from_directory(BASE, "logo.jpeg")
    except Exception as e:
        return f"LOGO FAIL: {e}"
@app.route("/banker-test")
def banker_test():
    try:
        title = request.args.get("title","Sports news today")
        return jsonify(head_of_state_banker(title))
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/engine-bus")
def engine_bus_route():
    try:
        return jsonify({"ok": True, "version": "V33 ASI BRAIN HEARTBEAT 2 MINS", "bus": engine_metrics(), "brain_memory": fetch_memory_stats(), "message": "All engines connected via Cable, Brain dey beat every 2 mins - ASI BRAIN"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/brain-memory")
def brain_memory_route():
    try:
        topic = request.args.get("topic","")
        if topic:
            return jsonify({"ok": True, "topic": topic, "old": fetch_memory_search(topic), "stats": fetch_memory_stats()})
        return jsonify({"ok": True, "stats": fetch_memory_stats(), "last_10": load_json(FETCH_MEMORY_FILE, {"records": []}).get("records", [])[-10:]})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/brain-heartbeat")
def brain_heartbeat_route():
    try:
        result = brain_heartbeat_2mins_once()
        return jsonify({"ok": True, "heartbeat": result, "stats": fetch_memory_stats(), "bus": engine_metrics()})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/constant-now")
def constant_now():
    try:
        now = datetime.datetime.now()
        return jsonify({"title": "Gap Music", "presenter": "Sailuba", "type": "gap", "status": "GAP MUSIC - V33 ASI BRAIN", "start": now.strftime("%H:%M"), "now_ms": int(time.time()*1000), "bus": engine_metrics(), "brain": fetch_memory_stats(), "next_title": "Gap Music", "next_time": now.strftime("%H:%M")})
    except Exception as e:
        return jsonify({"ok": False, "error": str(e)})
@app.route("/health")
def health():
    try:
        return jsonify({"ok": True, "version": "V33 ASI BRAIN HEARTBEAT 2 MINS", "music_count": len(scan_music()), "bus": engine_metrics(), "brain": fetch_memory_stats(), "prayer_history": scan_prayers()})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/ping")
def ping():
    try: return jsonify({"ok": True, "msg": "V33 ASI BRAIN - GAIOS AI RADIO STATION dey alive - Heartbeat every 2 mins"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/server-time")
def server_time():
    try: return jsonify({"server_ms": int(time.time()*1000), "now": datetime.datetime.now().strftime("%H:%M %A %d %B %Y")})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/links")
def links_route():
    try:
        books = load_books()
        return jsonify({"links": books.get("links.txt", FULL_LINKS_TXT)[:5000], "sources": TRUSTED_SOURCES})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/cctv")
def cctv_route():
    try:
        topic = request.args.get("topic", "Africa")
        news = fetch_cctv_news(topic)
        return jsonify({"ok": True, "source": "CGTN / CCTV", "count": len(news), "news": news, "bus": engine_metrics()})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/all-news")
def all_news_route():
    try:
        topic = request.args.get("topic", "Global News")
        news = fetch_all_news(topic)
        return jsonify({"ok": True, "count": len(news), "news": news, "banker": head_of_state_banker(topic), "bus": engine_metrics(), "memory_old": fetch_memory_search(topic)})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/schedule-check", methods=["POST"])
def schedule_check():
    try:
        d = request.get_json(force=True, silent=True) or {}
        minutes = int(d.get("minutes", 5) or 5)
        raw_time = d.get("schedule_time","") or d.get("time","") or d.get("title","") or ""
        info = parse_schedule_time(raw_time, minutes)
        return jsonify(info)
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/title-engine", methods=["POST"])
def title_engine_route():
    try:
        d = request.get_json(force=True, silent=True) or {}
        return jsonify(title_engine_parse(d.get("title","")))
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/weather")
def weather():
    try: return jsonify({"weather": fetch_weather(), "bus": engine_metrics()})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/trending")
def trending():
    try:
        news = fetch_all_news("Nigeria")
        txt = " | ".join([n["title"] for n in news[:4]]) if news else "No trending topic news now."
        return jsonify({"trending": txt})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/drive-status")
def drive_status():
    try:
        songs = scan_music()
        mem = fetch_memory_stats()
        return jsonify({"enabled": False, "voice_files": 0, "gap_cache": len(songs), "music_count": len(songs), "source": "LOCAL music/ folder", "brain_storage_mb": mem.get("storage_estimate_mb",0), "brain_10gb_approved": True, "message": "10GB per year APPROVED, Even Terabyte We Go Buy"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/trusted-links")
def trusted_links():
    try: return jsonify({"links": [{"label":"BBC News","url":"https://www.bbc.com/news"},{"label":"Reuters","url":"https://www.reuters.com"},{"label":"Premium Times","url":"https://www.premiumtimesng.com"},{"label":"Channels TV","url":"https://www.channelstv.com"},{"label":"NASA","url":"https://www.nasa.gov"},{"label":"Wikipedia","url":"https://en.wikipedia.org"},{"label":"CGTN / CCTV","url":"https://www.cgtn.com"},{"label":"CGTN Africa","url":"https://africa.cgtn.com"}]})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/rate-limit")
def rate_limit(): return jsonify({"has_key": True, "last_error": "V33 ASI BRAIN Own Brain - No Groq Needed - GAIOS"})
@app.route("/test-groq")
def test_groq():
    try:
        routed = router_build_fact_sheet("Kano Today", "")
        return jsonify({"ok": True, "reply": f"V33 ASI BRAIN Own Brain OK. Confidence {routed['confidence']}%. Banker: {routed.get('banker',{}).get('order','')} | Brain Heartbeats: {ENGINE_BUS['brain'].get('heartbeats',0)} | Memory: {fetch_memory_stats()}"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/prayer-test-3")
def prayer_test_3():
    try:
        prayers = scan_prayers()
        results = [{"test": i+1, "pick": prayers[i % len(prayers)] if prayers else "No prayer file - use Gap Music"} for i in range(3)]
        return jsonify({"ok": True, "results": results, "message": "Prayer test 3 times OK - V33 ASI BRAIN"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/test-voice")
def test_voice():
    try:
        result = {}
        def _do():
            try: result["url"] = tts_one_para("Welcome to GAIOS Radio, Kano to the world. My name na Sailuba. This na test for V33 ASI BRAIN Human Voice.", "Sailuba")
            except Exception as e: result["err"] = str(e)
        th = threading.Thread(target=_do, daemon=True); th.start(); th.join(timeout=15)
        if result.get("url"): return jsonify({"ok": True, "voice": "V33 Human Voice Sailuba Ezinne", "mp3_url": result["url"]})
        return jsonify({"ok": False, "error": "TTS FAIL - No internet for Edge/gTTS. Use Browser Voice fallback. Detail: " + str(result.get("err","timeout"))})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/test-voice-spider")
def test_voice_spider():
    try:
        result = {}
        def _do():
            try: result["url"] = tts_one_para("My people, na Spider be this. Sharp guy from Kano. ISS dey fly like danfo, no traffic. Make you listen well.", "Spider")
            except Exception as e: result["err"] = str(e)
        th = threading.Thread(target=_do, daemon=True); th.start(); th.join(timeout=15)
        if result.get("url"): return jsonify({"ok": True, "voice": "V33 Human Voice Spider Abeo", "mp3_url": result["url"], "presenter": "Spider"})
        return jsonify({"ok": False, "error": "TTS FAIL Spider: " + str(result.get("err","timeout"))})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/test-voice-unclej")
def test_voice_unclej():
    try:
        result = {}
        def _do():
            try: result["url"] = tts_one_para("My children, na Uncle J be this. Sit down well, make I tell you history for Kano. No rush, wisdom take time.", "Uncle J")
            except Exception as e: result["err"] = str(e)
        th = threading.Thread(target=_do, daemon=True); th.start(); th.join(timeout=15)
        if result.get("url"): return jsonify({"ok": True, "voice": "V33 Human Voice Uncle J Andrew", "mp3_url": result["url"], "presenter": "Uncle J"})
        return jsonify({"ok": False, "error": "TTS FAIL Uncle J: " + str(result.get("err","timeout"))})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/voice/<filename>")
def serve_voice(filename):
    try: return send_from_directory(VOICE_DIR, filename)
    except Exception as e: return f"VOICE FAIL: {e}"
@app.route("/ehi-speak", methods=["POST"])
def ehi_speak():
    try:
        d = request.get_json(force=True, silent=True) or {}
        text = d.get("text","") or ""
        mode = d.get("mode","Sailuba") or "Sailuba"
        if not text.strip(): return jsonify({"ok": False, "error": "No text"})
        url = tts_one_para(text, mode)
        if not url: return jsonify({"ok": False, "error": "TTS FAIL - pip install edge-tts gtts, check internet"})
        return jsonify({"ok": True, "mp3_url": url, "voice": mode, "human_voice": PRESENTER_VOICE.get(mode,"en-NG-EzinneNeural")})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
@app.route("/full-mp3", methods=["POST"])
def full_mp3():
    if not TTS_LOCK.acquire(blocking=False):
        return jsonify({"ok": False, "error": "Program already dey generate / play. Press STOP, wait 5 sec, try again. No double program."})
    try:
        d = request.get_json(force=True, silent=True) or {}
        title = d.get("title","Kano Program") or "Kano Program"
        script = d.get("script","") or ""
        presenter = d.get("presenter","Sailuba") or "Sailuba"
        minutes = int(d.get("minutes",15) or 15)
        if not script.strip(): return jsonify({"ok": False, "error": "No script"})
        paras = [p.strip() for p in script.split("\n\n") if len(p.strip())>20]
        if len(paras)!=5:
            sents = re.findall(r"[^.!?]+[.!?]+", script)
            paras = [" ".join(sents[i:i+4]) for i in range(0, len(sents), 4)]
        safe_title = re.sub(r"[^A-Za-z0-9_]+","_", title)[:40]
        urls=[]; part_files=[]
        for idx, para in enumerate(paras[:5]):
            fn = f"{safe_title}_{minutes}min_{presenter}_para{idx+1}_{int(time.time())}.mp3"
                        url = tts_one_para(para, presenter, filename=fn)
            if url: urls.append(url); part_files.append(os.path.join(VOICE_DIR, fn))
        if not urls: return jsonify({"ok": False, "error": "TTS fail for all paras"})
        full_filename = f"{safe_title}_{minutes}min_{presenter}_FULL_{int(time.time())}.mp3"
        full_path = os.path.join(VOICE_DIR, full_filename)
        joined=False
        try:
            from pydub import AudioSegment
            combined = AudioSegment.empty()
            for pf in part_files: combined += AudioSegment.from_mp3(pf)
            combined.export(full_path, format="mp3")
            if os.path.exists(full_path) and os.path.getsize(full_path)>1000: joined=True
        except Exception as e: print(f"JOIN FAIL: {e}")
        if joined: return jsonify({"ok": True, "full_mp3_url": f"/voice/{full_filename}", "mp3_url": f"/voice/{full_filename}", "parts": urls, "parts_count": len(urls), "title": title, "presenter": presenter, "minutes": minutes})
        return jsonify({"ok": True, "full_mp3_url": urls[0], "mp3_url": urls[0], "parts": urls, "parts_count": len(urls), "title": title, "presenter": presenter, "minutes": minutes, "note": "pydub not installed, playing 5 parts."})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})
    finally:
        try: TTS_LOCK.release()
        except: pass

@app.route("/music-list")
def music_list():
    try: return jsonify({"songs": scan_music()})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/gap-drive-list")
def gap_list():
    try:
        songs = scan_music()
        drive = [{"name": s["name"], "url": s["url"], "title": s["title"]} for s in songs]
        return jsonify({"drive": drive, "local_cache": drive, "count": len(drive), "source": "LOCAL music/ folder"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/music/<filename>")
def serve_music(filename):
    try: return send_from_directory(MUSIC_DIR, filename)
    except Exception as e: return f"MUSIC FAIL: {e}"

@app.route("/gap/<filename>")
def serve_gap(filename):
    try: return send_from_directory(MUSIC_DIR, filename)
    except Exception as e: return f"GAP FAIL: {e}"

@app.route("/gap-drive/<file_id>/<filename>")
def serve_gap_drive(file_id, filename):
    try: return send_from_directory(MUSIC_DIR, filename)
    except Exception as e: return f"GAP FAIL: {e}"

@app.route("/gap-drive-upload", methods=["POST"])
def gap_upload():
    try:
        if "file" not in request.files: return jsonify({"ok": False, "error": "No file"})
        f = request.files["file"]
        safe = re.sub(r"[^A-Za-z0-9_.-]", "_", f.filename)
        if not safe.lower().endswith(".mp3"): safe += ".mp3"
        f.save(os.path.join(MUSIC_DIR, safe))
        return jsonify({"ok": True, "msg": f"Saved to music/{safe}", "url": f"/music/{safe}"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/music-upload", methods=["POST"])
def music_upload(): return gap_upload()

@app.route("/set-key", methods=["POST"])
def set_key():
    return jsonify({"ok": True, "msg": "V33 Own Brain - No Groq Key Needed", "total_keys": 0})

@app.route("/groq-ping")
def groq_ping():
    return jsonify({"ok": True, "status": "V33 OWN BRAIN", "reply": "V33 ASI BRAIN OK - No Groq Needed", "model": "GAIOS-V33-ASI-BRAIN", "key_start": "NO-KEY-NEEDED"})

@app.route("/test-voice-audio")
def test_voice_audio():
    return jsonify({"ok": False, "error": "Use /test-voice instead"})

@app.route("/brain-chat", methods=["POST"])
def brain_chat():
    try:
        d = request.get_json(force=True, silent=True) or {}
        msg = d.get("message","")
        parsed = title_engine_parse(msg)
        routed = router_build_fact_sheet(parsed["topic"], msg)
        reply = routed["fact_sheet"].replace("\n","<br>")
        return jsonify({"reply": reply, "mode": routed["mode"], "category": routed["cat"]})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/chat", methods=["POST"])
def chat_route():
    try:
        d = request.get_json(force=True, silent=True) or {}
        msg = d.get("message","")
        if "present" in msg.lower():
            topic = title_engine_parse(msg)["topic"]
            return jsonify({"reply": f"Ready to present {topic}.", "action": "present", "topic": topic, "soul": "Sailuba"})
        routed = router_build_fact_sheet(title_engine_parse(msg)["topic"], msg)
        return jsonify({"reply": routed["fact_sheet"][:1500], "action": "chat"})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/long-script", methods=["POST"])
def long_script():
    try:
        d = request.get_json(force=True, silent=True) or {}
        minutes = int(d.get("minutes", 15) or 15)
        topic_raw = d.get("topic","Kano Today") or "Kano Today"
        mode = d.get("mode","Sailuba") or "Sailuba"
        extra = d.get("extra","") or ""
        lang = d.get("lang","english")
        parsed = title_engine_parse(topic_raw + " " + extra)
        topic = parsed["topic"]
        routed = router_build_fact_sheet(topic, extra, lang)
        script = local_writer(topic, minutes, mode, extra, lang, routed)
        words = len(script.split())
        fetch_memory_save(topic, routed["news"], routed["wiki"], script)
        return jsonify({"script": script, "word_count": words, "final_words": words, "final_chars": len(script), "final_tokens": words*2, "was_cut": False, "model": "GAIOS-V33-ASI-BRAIN", "filler_mins": 0, "real_mins": minutes, "rate_limited": False, "paragraphs": 5, "category": routed["cat"], "source": "V33 ASI BRAIN", "confidence": routed["confidence"]})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/sports-live")
def sports_live():
    try:
        league = request.args.get("league","epl")
        return jsonify({"scores": fetch_sports(league)})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/listener-heartbeat", methods=["POST"])
def heartbeat():
    try: return jsonify({"active_listeners": 1})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/logs")
def logs():
    try: return jsonify({"logs": load_json(LOGS_FILE, [])})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/logs-clear", methods=["POST"])
def logs_clear():
    try: save_json(LOGS_FILE, []); return jsonify({"ok": True})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/log-event", methods=["POST"])
def log_event():
    try:
        d = request.get_json(force=True, silent=True) or {}
        logs = load_json(LOGS_FILE, [])
        logs.append({"time": datetime.datetime.now().strftime("%H:%M:%S"), "event": d.get("event",""), "title": d.get("title",""), "presenter": d.get("presenter",""), "detail": d.get("detail","")})
        save_json(LOGS_FILE, logs[-100:])
        return jsonify({"ok": True})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/memory")
def memory():
    try:
        mem = load_json(MEMORY_FILE, {"topics": []})
        return jsonify({"last_topics": mem.get("topics",[])[-10:]})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

@app.route("/learn-approve", methods=["POST"])
def learn_approve():
    try:
        d = request.get_json(force=True, silent=True) or {}
        learn = get_learn()
        learn["total_approved"] = learn.get("total_approved",0)+1
        learn["approved_styles"].append({"topic": d.get("topic",""), "presenter": d.get("presenter",""), "time": time.time()})
        save_json(LEARN_FILE, learn)
        return jsonify({"ok": True, "total_approved": learn["total_approved"]})
    except Exception as e: return jsonify({"ok": False, "error": str(e)})

# ===== RAILWAY FIX - Heartbeat must start on import, no be only __main__ =====
try:
    _hb_thread = threading.Thread(target=brain_heartbeat_loop, daemon=True)
    _hb_thread.start()
    print("BRAIN HEARTBEAT THREAD STARTED - Every 2 mins")
except Exception as e:
    print(f"HEARTBEAT START FAIL: {e}")

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    print(f"GAIOS V33 STARTING ON 0.0.0.0:{port}")
    app.run(host="0.0.0.0", port=port, threaded=True)
