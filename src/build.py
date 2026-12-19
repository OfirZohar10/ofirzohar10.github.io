"""Builds the site from src/tools.json and src/categories.json.
Run from the repo root:  python3 src/build.py
"""
import json, html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from illus import illus
from guides import GUIDES
from legal import PAGES as LEGAL, EMAIL
from urllib.parse import quote
from urllib.parse import urlparse

SITE = "https://ofirzohar10.github.io"
UPDATED = "דצמבר 2026"
LASTMOD = "2026-12-13"
VER = "25"
GOOGLE_VERIFY = "bjIS0KMdbDQUgFLEk7kL2SwrpO6dOImrn3WU7TO2WQE"
GTAG_ID = "G-FZJ4C5WGDJ"  # Google Analytics 4 measurement ID (מזהה מדידה)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "src/categories.json"), encoding="utf-8"))
T = json.load(open(os.path.join(ROOT, "src/tools.json"), encoding="utf-8"))
NEWS = sorted(json.load(open(os.path.join(ROOT, "src/news.json"), encoding="utf-8")), key=lambda n: n["date"], reverse=True)
TASKS = json.load(open(os.path.join(ROOT, "src/tasks.json"), encoding="utf-8"))
_names = {t["name"] for t in T}
for _k in TASKS:
    _bad = [n for n in _k["t"] if n not in _names]
    if _bad: raise SystemExit(f"unknown tools in task {_k['n']}: {_bad}")
CAT = {c["id"]: c for c in C}
e = lambda s: html.escape(str(s), quote=True)

ASK = {"assistants": "לשאול שאלות ולקבל עזרה כללית", "research": "לחקור נושא ולמצוא מקורות", "slides": "להכין מצגת",
       "productivity": "לנהל משימות ויומן", "meetings": "לתמלל ולסכם פגישות", "writing": "לכתוב, לתקן או לתרגם",
       "websites": "לבנות אתר", "apps": "לבנות אפליקציה", "coding": "לתכנת", "images": "ליצור תמונה או לוגו",
       "design": "לעצב פוסט או באנר", "video": "ליצור סרטון", "video-edit": "לערוך סרטון", "audio": "קול, הקראה או מוזיקה",
       "automation": "להפוך משימות לאוטומטיות", "learning": "ללמוד למבחן או שפה"}

ICON = {
 "assistants": '<path d="M8 11h24v14H18l-6 5v-5H8z"/><circle cx="15" cy="18" r="1.6"/><circle cx="20" cy="18" r="1.6"/><circle cx="25" cy="18" r="1.6"/>',
 "research": '<circle cx="18" cy="18" r="8"/><path d="m24 24 7 7"/>',
 "slides": '<rect x="7" y="9" width="26" height="17" rx="2"/><path d="M20 26v6m-5 0h10M12 21l5-5 4 3 6-6"/>',
 "productivity": '<rect x="9" y="8" width="22" height="25" rx="3"/><path d="m13 16 3 3 5-5M13 26h14"/>',
 "meetings": '<rect x="15" y="6" width="10" height="17" rx="5"/><path d="M10 19a10 10 0 0 0 20 0M20 29v5"/>',
 "writing": '<path d="M27 7l6 6-16 16-8 2 2-8z"/><path d="M24 10l6 6"/>',
 "websites": '<rect x="6" y="8" width="28" height="24" rx="3"/><path d="M6 15h28M11 11.5h1m3 0h1"/>',
 "apps": '<rect x="12" y="5" width="16" height="30" rx="4"/><path d="M18 30h4"/>',
 "coding": '<path d="m14 13-7 7 7 7m12-14 7 7-7 7M22 10l-4 20"/>',
 "images": '<rect x="6" y="8" width="28" height="24" rx="3"/><circle cx="14" cy="16" r="3"/><path d="m6 28 9-8 6 5 5-4 8 7"/>',
 "design": '<path d="M20 6a14 14 0 1 0 0 28c2 0 2.5-2 1.5-3.5S21 27 23 27h4a7 7 0 0 0 7-7c0-8-6-14-14-14z"/><circle cx="13" cy="18" r="1.8"/><circle cx="19" cy="12" r="1.8"/><circle cx="26" cy="15" r="1.8"/>',
 "video": '<rect x="5" y="11" width="21" height="18" rx="3"/><path d="m26 17 9-5v16l-9-5"/>',
 "video-edit": '<circle cx="11" cy="12" r="4"/><circle cx="11" cy="28" r="4"/><path d="m14 15 19 14M14 25 33 11"/>',
 "audio": '<path d="M15 29V10l16-4v19"/><circle cx="11" cy="29" r="4"/><circle cx="27" cy="25" r="4"/>',
 "automation": '<path d="M22 5 9 22h10l-2 13 14-18H21z"/>',
 "learning": '<path d="M4 15 20 8l16 7-16 7z"/><path d="M11 18v8c5 4 13 4 18 0v-8M36 15v9"/>',
}
def icon(cid, cls=""):
    return f'<svg {cls} viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[cid]}</svg>'

LOGO = '<svg viewBox="0 0 40 40" aria-hidden="true"><rect width="40" height="40" rx="11" fill="#0f6e56"/><circle cx="19" cy="21" r="11.5" fill="none" stroke="#ffffff" stroke-width="2.6"/><path d="M24.5 15.5 20.6 22.6 13.5 26.5 17.4 19.4z" fill="#ffffff"/><path d="M24.5 15.5 17.4 19.4 20.6 22.6z" fill="#ff6b5b"/><circle cx="19" cy="21" r="1.6" fill="#0f6e56"/><path d="M32 3.5l1.3 3.2 3.2 1.3-3.2 1.3L32 12.5l-1.3-3.2-3.2-1.3 3.2-1.3z" fill="#ffc85a"/></svg>'
FAVICON = "data:image/svg+xml," + LOGO.replace('"', "'").replace("#", "%23").replace("<", "%3C").replace(">", "%3E")

def head(title, desc, path, extra="", img="home"):
    url = SITE + path
    imgurl = f"{SITE}/og/{img}.png"
    ga = ""
    if GTAG_ID:
        ga = f"""<script async src="https://www.googletagmanager.com/gtag/js?id={GTAG_ID}"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', '{GTAG_ID}');
</script>"""
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
{ga}
<meta name="google-site-verification" content="{GOOGLE_VERIFY}" />
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:locale" content="he_IL">
<meta property="og:image" content="{imgurl}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{imgurl}">
<link rel="icon" href="{FAVICON}">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="theme-color" content="#0f6e56">
<link rel="apple-touch-icon" href="/icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="מצפן AI">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={VER}">
{extra}
</head>
<body>'''

def nav():
    return f"""<header class="top"><div class="wrap nav">
  <a class="logo" href="/">{LOGO}<span class="brand">מצפן <em>AI</em></span></a>
  <nav><a href="/prompts/">מחולל פרומפטים</a><a href="/news/">חדש ב-AI</a><a href="/guides/">מדריכים</a><a href="/quiz/">איזה כלי מתאים לי?</a>
    <a class="navbtn" href="/my/" aria-label="הכלים שלי"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-9.3-9.5C1.4 7.4 3.7 4 7.2 4c2 0 3.6 1.1 4.8 2.8C13.2 5.1 14.8 4 16.8 4c3.5 0 5.8 3.4 4.5 7-1.8 4.9-9.3 9.5-9.3 9.5z"/></svg><span>הכלים שלי</span><b id="favcount" hidden>0</b></a>
    <button class="navbtn" type="button" id="install" aria-label="התקנת האפליקציה"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m0 0-4.5-4.5M12 15l4.5-4.5M5 19h14"/></svg><span>התקנה</span></button>
    <button class="navbtn menubtn" type="button" id="menubtn" aria-expanded="false" aria-controls="mnav" aria-label="תפריט"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button></nav>
</div>
<div class="mnav" id="mnav" hidden><div class="wrap">
  <a href="/">ראשי</a><a href="/prompts/">מחולל פרומפטים</a><a href="/quiz/">איזה כלי מתאים לי?</a><a href="/news/">חדש ב-AI</a><a href="/guides/">מדריכים</a><a href="/my/">הכלים שלי</a><a href="/#cats">כל הקטגוריות</a>
</div></div></header>"""

def count(cid):
    return sum(1 for t in T if t["cat"] == cid)

def card(t):
    host = urlparse(t["url"]).netloc
    tags = f'<span>{"חינם + בתשלום" if t["free"] else "בתשלום"}</span>' + ('<span>עובד בעברית</span>' if t["hebrew"] else "")
    pick = '<span class="pick">הבחירה שלנו</span>' if t.get("pick") else ""
    return f"""<article class="card{" top" if t.get("pick") else ""}" data-f="{int(t["free"])}" data-he="{int(t["hebrew"])}" data-name="{e(t["name"])}">
<h3><span class="av">{e(t["name"][0])}<img src="https://www.google.com/s2/favicons?domain={e(host)}&amp;sz=64" alt="" loading="lazy" onerror="this.remove()"></span>{e(t["name"])}{pick}<button class="fav" type="button" data-fav="{e(t["name"])}" aria-pressed="false" aria-label="שמירת {e(t["name"])} בכלים שלי"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 20.5s-7.5-4.6-9.3-9.5C1.4 7.4 3.7 4 7.2 4c2 0 3.6 1.1 4.8 2.8C13.2 5.1 14.8 4 16.8 4c3.5 0 5.8 3.4 4.5 7-1.8 4.9-9.3 9.5-9.3 9.5z"/></svg></button></h3>
<p>{e(t["desc"])}</p>
<div class="foot"><div class="tags">{tags}</div><a class="go" href="{e(t["url"])}" target="_blank" rel="noopener">לאתר ←</a></div>
</article>"""

def ccards(limit=None):
    return "".join(f"""<a class="ccard{" extra" if limit and i >= limit else ""}" style="--h:{c["h"]}" href="/{c["id"]}/">{illus(c["id"], c["h"])}<div class="cb"><b>{e(c["name"])}</b><span>{e(c["desc"])}</span><small>{count(c["id"])} כלים</small></div></a>""" for i, c in enumerate(C))

def pills(exclude=None):
    return "".join(f'<a style="--h:{c["h"]}" href="/{c["id"]}/">{icon(c["id"])}{e(c["name"])}</a>' for c in C if c["id"] != exclude)

NOTE = '<p class="note"><b>חינם + בתשלום</b>: אפשר להתחיל בחינם, עם הגבלות על כמות או פיצ\'רים. לשימוש מלא יש מנוי בתשלום. התווית "עובד בעברית" מסמנת כלים שאפשר לכתוב להם בעברית ולקבל תוצאה טובה. התמיכה משתנה מכלי לכלי, ולכן כדאי לנסות בעצמכם.</p>'

def footer():
    return f"""<footer><div class="wrap">
<p><strong>מצפן AI</strong> · מדריך עצמאי בעברית, ללא קשר לחברות שמופיעות בו.</p>
<p>המידע נכון ל{UPDATED}. מחירים ותוכניות חינמיות משתנים לעיתים קרובות, לכן כדאי לבדוק באתר של כל כלי לפני הרשמה.</p>
<p>האתר משתמש ב-Google Analytics כדי לספור כניסות ולהבין באילו דפים משתמשים, כסטטיסטיקה כללית בלבד.</p>
<p>האתר מתעדכן באופן שוטף · עדכון אחרון: {dmy(NEWS[0]["date"])} · <a href="/news/">חדש ב-AI</a></p>
<p>שמות הכלים והלוגואים שייכים לבעליהם. חלק מהקישורים עשויים להיות קישורי שותפים.</p>
<nav class="flinks" aria-label="מידע">{"".join(f'<a href="/{x["id"]}/">{e(x["title"])}</a>' for x in LEGAL)}</nav>
</div></footer>
<dialog id="installHelp" aria-labelledby="ih-t">
  <h2 id="ih-t">התקנת מצפן AI</h2>
  <p>האתר עובד כמו אפליקציה: אייקון במסך הבית, פתיחה במסך מלא ועבודה גם בלי אינטרנט. זה לוקח 10 שניות:</p>
  <div class="os" data-os="inapp" hidden>
    <h3>קודם צריך לצאת מהאפליקציה</h3>
    <p class="warn">האתר נפתח עכשיו בתוך וואטסאפ, אינסטגרם או פייסבוק, ושם אי אפשר להתקין.</p>
    <ol><li>לוחצים על <i class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="5" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="12" cy="19" r="1.6"/></svg></i> או על <i class="ico"><svg viewBox="0 0 24 24"><path d="M12 3v12M8 7l4-4 4 4M6 11H5v10h14V11h-1"/></svg></i> בפינת המסך.</li><li>בוחרים <b>"פתיחה בדפדפן"</b> (או "פתיחה ב-Safari" / "פתיחה ב-Chrome").</li><li>בדפדפן לוחצים שוב על כפתור "התקנה" באתר.</li></ol>
  </div>
  <div class="os" data-os="ios" hidden>
    <h3>באייפון</h3>
    <ol><li>לוחצים על כפתור השיתוף <i class="ico"><svg viewBox="0 0 24 24"><path d="M12 3v12M8 7l4-4 4 4M6 11H5v10h14V11h-1"/></svg></i> (בתחתית המסך ב-Safari, או ליד שורת הכתובת).</li><li>גוללים למטה ובוחרים <b>"הוספה למסך הבית"</b> <i class="ico"><svg viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8M8 12h8"/></svg></i></li><li>לוחצים <b>"הוספה"</b> בפינה, וזהו.</li></ol>
  </div>
  <div class="os" data-os="android" hidden>
    <h3>באנדרואיד</h3>
    <ol><li>לוחצים על שלוש הנקודות <i class="ico"><svg viewBox="0 0 24 24"><circle cx="12" cy="5" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="12" cy="19" r="1.6"/></svg></i> למעלה ב-Chrome.</li><li>בוחרים <b>"התקנת אפליקציה"</b> או <b>"הוספה למסך הבית"</b>.</li><li>מאשרים, וזהו.</li></ol>
  </div>
  <div class="os" data-os="desktop" hidden>
    <h3>במחשב (Chrome או Edge)</h3>
    <ol><li>לוחצים על סמל ההתקנה <i class="ico"><svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="13" rx="2"/><path d="M12 8v6M9 11l3 3 3-3M8 21h8"/></svg></i> בצד שורת הכתובת.</li><li>לוחצים <b>"התקנה"</b>.</li></ol>
  </div>
  <p class="osall"><button type="button" id="osall">הוראות למכשיר אחר</button></p>
  <form method="dialog"><button class="go solid">הבנתי</button></form>
</dialog>
<script src="/assets/app.js?v={VER}"></script>
</body>
</html>
"""

def data_json():
    d = {"cats": [{"id": c["id"], "name": c["name"], "alias": c["alias"], "ask": ASK[c["id"]]} for c in C],
         "tools": [{k: t[k] for k in ("cat", "name", "desc", "url", "free", "hebrew")} | ({"pick": True} if t.get("pick") else {}) for t in T],
         "tasks": TASKS}
    return json.dumps(d, ensure_ascii=False).replace("</", "<\\/")

def home():
    return head("מצפן AI: כל כלי הבינה המלאכותית הטובים, בעברית ולפי קטגוריות",
                "מדריך בעברית לכלי הבינה המלאכותית הטובים ביותר, לפי קטגוריות: מצגות, בניית אתרים, תמונות, וידאו, תכנות ועוד. חיפוש חכם שממליץ על הכלי המתאים לכל משימה, וסינון לכלים חינמיים ובעברית.", "/") + nav() + f"""
<section class="hero"><div class="deco" aria-hidden="true"><span class="bub b0" style="--h:22">{icon('slides')}</span><span class="bub b1" style="--h:318">{icon('images')}</span><span class="bub b2" style="--h:4">{icon('video')}</span><span class="bub b3" style="--h:45">{icon('audio')}</span><span class="bub b4" style="--h:228">{icon('coding')}</span><span class="bub b5" style="--h:212">{icon('websites')}</span></div><div class="wrap">
  <a class="live" href="/news/"><i></i>עודכן {dmy(NEWS[0]["date"])} · {e(NEWS[0]["title"])}</a>
  <h1>מוצאים את כלי ה-AI <span>שמתאים בדיוק לכם</span></h1>
  <p>{len(T)} כלי הבינה המלאכותית הטובים ביותר היום, מסודרים ב-{len(C)} קטגוריות. כותבים מה רוצים לעשות, במילים שלכם, ומקבלים את הכלי הכי מתאים ושאלה מוכנה לשליחה.</p>
  <label class="search"><svg viewBox="0 0 24 24" fill="none" stroke-width="2.4" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.8-4.8"/></svg>
  <input id="q" type="search" placeholder="מה אתה רוצה לעשות? למשל: לתכנן טיול לפריז" aria-label="חיפוש כלים" autocomplete="off"></label>
  <div class="hint">נסו: <button data-try="תכנון טיול לפריז">תכנון טיול לפריז</button><button data-try="קורות חיים למשרה ראשונה">קורות חיים</button><button data-try="לוגו למספרה">לוגו למספרה</button><button data-try="שיר ליום הולדת של אמא">שיר ליום הולדת</button></div>
  <div class="hfil"><label class="tog"><input type="checkbox" id="fr"> רק עם גרסה חינמית</label><label class="tog"><input type="checkbox" id="he"> רק בעברית</label></div>
</div></section>

<section class="results" id="results" hidden aria-live="polite"></section>

<section class="cats wrap" id="cats">
  <div class="sh"><h2>קטגוריות</h2><p>בחרו מה אתם רוצים לעשות</p></div>
  <nav class="cgrid limited" id="cgrid" aria-label="קטגוריות">{ccards(8)}</nav>
  <p class="morecats"><button class="go" type="button" id="morecats" aria-expanded="false" aria-controls="cgrid">עוד {len(C) - 8} קטגוריות ↓</button></p>
</section>

<section class="wrap strip" id="more">
  <div class="sh"><h2>עוד במצפן</h2><div class="sbtns"><button class="go" type="button" data-scroll="1" aria-label="הקודם">→</button><button class="go" type="button" data-scroll="-1" aria-label="הבא">←</button></div></div>
  <div class="srow" id="srow">
    <a class="scard sq" href="/quiz/"><span class="slabel">שאלון</span><b>איזה כלי מתאים לי?</b><span>3 שאלות קצרות והמלצה אישית</span></a>
    <a class="scard sp" href="/prompts/"><span class="slabel">כלי</span><b>מחולל פרומפטים</b><span>ממלאים כמה פרטים ומקבלים שאלה מושלמת</span></a>
    {"".join(f'<a class="scard sn" href="/news/"><span class="slabel">חדש · {dmy(n["date"])}</span><b>{e(n["title"])}</b></a>' for n in home_news())}
    {"".join(f'<a class="scard sg" href="/guides/{g["id"]}/"><span class="slabel">מדריך</span><b>{e(g["title"])}</b><span>{e(g["short"])}</span></a>' for g in GUIDES)}
  </div>
</section>
<script type="application/json" id="data">{data_json()}</script>
""" + footer()

def cat_page(c):
    n = count(c["id"])
    ts = [t for t in T if t["cat"] == c["id"]]
    return head(f'{c["h1"]}: {n} הכלים הטובים ב-2026 | מצפן AI', c["intro"][:155], f'/{c["id"]}/', img=c["id"]) + nav() + f"""
<section class="phead wrap">
  <div class="ptext">
    <div class="crumb"><a href="/">ראשי</a> › {e(c["name"])}</div>
    <div class="ptitle" style="--h:{c["h"]}"><span class="ci">{icon(c["id"])}</span><h1>{e(c["h1"])}</h1></div>
    <p>{e(c["intro"])}</p>
    {share(c["h1"], f'/{c["id"]}/')}
  </div>
  {illus(c["id"], c["h"], "pill-ill")}
</section>
<main class="wrap">
  <div class="filters">
    <label class="tog"><input type="checkbox" id="fr"> רק עם גרסה חינמית</label>
    <label class="tog"><input type="checkbox" id="he"> רק בעברית</label>
    <span class="count" id="count">{n} כלים</span>
  </div>
  <div class="grid">{"".join(card(t) for t in ts)}</div>
  <div class="empty" id="empty" hidden>אין כלי שעונה על הסינון בקטגוריה הזו. נסו להסיר אחד מהסינונים.</div>
  {NOTE}
  <div class="others"><h2>קטגוריות נוספות</h2><div class="pills">{pills(c["id"])}</div></div>
</main>
""" + footer()

def notfound():
    return head("הדף לא נמצא | מצפן AI", "הדף שחיפשת לא קיים. חזרו לדף הבית של מצפן AI ומצאו את כלי ה-AI שאתם צריכים.", "/404.html", '<meta name="robots" content="noindex">') + nav() + f"""
<section class="hero wrap">
  <h1>הדף הזה <span>לא קיים</span></h1>
  <p>ייתכן שהקישור ישן או שנפלה טעות בכתובת. אפשר לחזור לדף הבית או לבחור קטגוריה:</p>
  <p><a class="go solid" href="/">לדף הבית ←</a></p>
</section>
<section class="cats wrap"><nav class="cgrid" aria-label="קטגוריות">{ccards()}</nav></section>
""" + footer()


TOOLS = {t["name"]: t for t in T}

def share(title, path):
    url = SITE + path
    wa = "https://wa.me/?text=" + quote(f"{title} - {url}")
    return f"""<div class="share"><a class="go" href="{wa}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.3.8 3.2.7a2.7 2.7 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3z"/></svg>שיתוף בוואטסאפ</a><button class="go" type="button" data-copy="{url}">העתקת קישור</button></div>"""

def gcards():
    return "".join(f"""<a class="ccard" style="--h:{g["illus"][1]}" href="/guides/{g["id"]}/">{illus(g["illus"][0], g["illus"][1])}<div class="cb"><b>{e(g["title"])}</b><span>{e(g["short"])}</span><small>לקריאה ←</small></div></a>""" for g in GUIDES)

def block(b):
    k, v = b
    if k == "h2": return f"<h2>{e(v)}</h2>"
    if k == "p": return f"<p>{e(v)}</p>"
    if k == "tip": return f'<div class="tip"><b>טיפ:</b> {e(v)}</div>'
    if k == "steps": return "<ol>" + "".join(f"<li>{e(x)}</li>" for x in v) + "</ol>"
    if k == "tools":
        missing = [n for n in v if n not in TOOLS]
        if missing: raise SystemExit(f"unknown tools in guide: {missing}")
        return '<div class="grid">' + "".join(f'<div style="--h:{CAT[TOOLS[n]["cat"]]["h"]}" class="gw">{card(TOOLS[n])}</div>' for n in v) + "</div>"
    raise SystemExit(f"unknown block {k}")

def guide_page(g):
    path = f'/guides/{g["id"]}/'
    others = [x for x in GUIDES if x["id"] != g["id"]]
    return head(f'{g["title"]} | מצפן AI', g["desc"], path, img="guide-" + g["id"]) + nav() + f"""
<section class="phead wrap">
  <div class="ptext">
    <div class="crumb"><a href="/">ראשי</a> › <a href="/guides/">מדריכים</a></div>
    <h1>{e(g["title"])}</h1>
    <p>{e(g["short"])}</p>
    {share(g["title"], path)}
  </div>
  {illus(g["illus"][0], g["illus"][1], "pill-ill")}
</section>
<main class="wrap"><article class="article">
{"".join(block(b) for b in g["blocks"])}
</article>
<p class="note">המידע נכון ל{UPDATED}. מחירים ותכונות של כלים משתנים, לכן כדאי לבדוק באתר של כל כלי.</p>
<div class="others"><h2>מדריכים נוספים</h2><div class="pills">{"".join(f'<a href="/guides/{x["id"]}/">{e(x["title"])}</a>' for x in others)}</div></div>
</main>
""" + footer()

def guides_index():
    return head("מדריכי AI בעברית | מצפן AI", "מדריכים קצרים ומעשיים בעברית לעבודה עם כלי בינה מלאכותית: כלים חינמיים לסטודנטים, הכנת מצגת עם AI, כלים שעובדים בעברית ועוד.", "/guides/", img="guides") + nav() + f"""
<section class="phead wrap"><div class="ptext">
  <div class="crumb"><a href="/">ראשי</a> › מדריכים</div>
  <h1>מדריכים</h1>
  <p>מדריכים קצרים ומעשיים: איזה כלי לבחור, איך להשתמש בו נכון, ואיך להוציא ממנו תוצאה טובה.</p>
</div></section>
<main class="wrap cats"><nav class="cgrid" aria-label="מדריכים">{gcards()}</nav></main>
""" + footer()

def dmy(iso):
    y, m, d = iso.split("-")
    return f"{int(d)}.{int(m)}.{y}"

def news_item(n):
    t = TOOLS.get(n.get("tool", ""))
    tl = f'<a href="/{t["cat"]}/">{e(t["name"])}</a> · ' if t else ""
    return f"""<article class="news"><time datetime="{n["date"]}">{dmy(n["date"])}</time><h3>{e(n["title"])}</h3><p>{e(n["text"])}</p>
<div class="nmeta">{tl}<a href="{e(n["url"])}" target="_blank" rel="noopener">מקור: {e(n["source"])} ←</a></div></article>"""

def home_news():
    out, seen = [], set()
    for n in NEWS:
        if n.get("tool") not in seen:
            out.append(n); seen.add(n.get("tool"))
        if len(out) == 3: break
    return out

def news_page():
    return head("חדש ב-AI: עדכונים שוטפים על כלי בינה מלאכותית | מצפן AI", "עדכונים שוטפים בעברית על כלי בינה מלאכותית: מודלים חדשים, פיצ'רים חדשים ושינויים חשובים ב-ChatGPT, Gemini, Claude, Canva ועוד, עם קישור למקור.", "/news/", img="news") + nav() + f"""
<section class="phead wrap"><div class="ptext">
  <div class="crumb"><a href="/">ראשי</a> › חדש ב-AI</div>
  <h1>חדש ב-AI</h1>
  <p>העדכונים החשובים בכלי הבינה המלאכותית, בקצרה ובעברית, עם קישור למקור. עדכון אחרון: {dmy(NEWS[0]["date"])}.</p>
  {share("חדש ב-AI", "/news/")}
</div></section>
<main class="wrap"><div class="newslist">{"".join(news_item(n) for n in NEWS)}</div></main>
""" + footer()

def prompts_page():
    n = sum(1 for t in TASKS if t.get("f"))
    return head("מחולל פרומפטים בעברית: שאלה מושלמת לכל כלי AI | מצפן AI", "מחולל פרומפטים חינמי בעברית: בוחרים משימה, ממלאים כמה פרטים, ומקבלים שאלה מפורטת ומדויקת לשליחה ל-ChatGPT, Claude, Gemini ועוד, עם הכלי הכי מתאים למשימה.", "/prompts/", img="prompts") + nav() + f"""
<section class="phead wrap" id="pgen">
  <div class="ptext">
    <div class="crumb"><a href="/">ראשי</a> › מחולל פרומפטים</div>
    <h1>מחולל פרומפטים</h1>
    <p>התשובה של כלי AI טובה בדיוק כמו השאלה שלכם. בוחרים משימה, ממלאים כמה פרטים, ומקבלים שאלה מפורטת שמוכנה לשליחה, עם הכלי הכי מתאים. {n} משימות, בעברית ובחינם.</p>
    {share("מחולל פרומפטים בעברית", "/prompts/")}
  </div>
  {illus("writing", 340, "pill-ill")}
</section>
<main class="wrap">
  <div class="sh"><h2>בחרו משימה</h2><p>אפשר גם לכתוב משימה חופשית <a href="/" style="color:var(--acc)">בחיפוש בדף הבית</a></p></div>
  <div class="pchips" id="pchips" role="group" aria-label="משימות"></div>
  <div id="pout" class="pout"></div>
</main>
<script type="application/json" id="data">{data_json()}</script>
""" + footer()

def quiz_page():
    return head("איזה כלי AI מתאים לי? שאלון קצר | מצפן AI", "עונים על 3 שאלות קצרות ומקבלים המלצה אישית על כלי ה-AI שהכי מתאים לכם, כולל כלים חינמיים וכלים שעובדים בעברית.", "/quiz/") + nav() + f"""
<section class="phead wrap"><div class="ptext">
  <div class="crumb"><a href="/">ראשי</a> › איזה כלי מתאים לי?</div>
  <h1>איזה כלי AI מתאים לי?</h1>
  <p>שלוש שאלות קצרות, והמלצה אישית בסוף.</p>
</div>{illus("assistants", 195, "pill-ill")}</section>
<section class="quiz" id="quiz"><div class="wrap"><div id="qbody" aria-live="polite"></div></div></section>
<script type="application/json" id="data">{data_json()}</script>
""" + footer()

def legal_block(b):
    k, v = b
    if k == "h2": return f"<h2>{e(v)}</h2>"
    if k == "p": return f"<p>{e(v)}</p>"
    if k == "ul": return "<ul>" + "".join(f"<li>{e(x)}</li>" for x in v) + "</ul>"
    if k == "html": return v
    raise SystemExit(f"unknown block {k}")

def legal_page(x):
    return head(f'{x["title"]} | מצפן AI', x["desc"], f'/{x["id"]}/') + nav() + f"""
<section class="phead wrap"><div class="ptext">
  <div class="crumb"><a href="/">ראשי</a> › {e(x["title"])}</div>
  <h1>{e(x["title"])}</h1>
  <p>{e(x["intro"])}</p>
</div></section>
<main class="wrap"><article class="article legal">{"".join(legal_block(b) for b in x["blocks"])}</article></main>
""" + footer()

def my_page():
    return head("הכלים שלי | מצפן AI", "הכלים ששמרתם במצפן AI.", "/my/", '<meta name="robots" content="noindex">') + nav() + f"""
<section class="phead wrap"><div class="ptext">
  <div class="crumb"><a href="/">ראשי</a> › הכלים שלי</div>
  <h1>הכלים שלי</h1>
  <p>הכלים ששמרתם בלחיצה על הלב. הרשימה נשמרת בדפדפן שלכם בלבד, בלי הרשמה.</p>
</div></section>
<main class="wrap"><div id="mylist"></div></main>
<script type="application/json" id="data">{data_json()}</script>
""" + footer()

def write(path, s):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

write("404.html", notfound())
write("index.html", home())
write("news/index.html", news_page())
write("my/index.html", my_page())
write("quiz/index.html", quiz_page())
for x in LEGAL:
    write(f'{x["id"]}/index.html', legal_page(x))
write("prompts/index.html", prompts_page())
write("guides/index.html", guides_index())
for g in GUIDES:
    write(f'guides/{g["id"]}/index.html', guide_page(g))
for c in C:
    write(f'{c["id"]}/index.html', cat_page(c))
urls = [SITE + "/"] + [f'{SITE}/{c["id"]}/' for c in C] + [SITE + "/guides/"] + [f'{SITE}/guides/{g["id"]}/' for g in GUIDES] + [SITE + "/news/", SITE + "/prompts/", SITE + "/quiz/"] + [f'{SITE}/{x["id"]}/' for x in LEGAL]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for u in urls) + "</urlset>\n")
core = ["/", "/news/", "/my/", "/prompts/", "/quiz/", "/contact/", "/guides/", "/404.html", f"/assets/style.css?v={VER}", f"/assets/app.js?v={VER}", "/manifest.webmanifest", "/icons/icon-192.png"] + [f'/{c["id"]}/' for c in C] + [f'/guides/{g["id"]}/' for g in GUIDES]
write("sw.js", open(os.path.join(ROOT, "src/sw.template.js"), encoding="utf-8").read().replace("__VER__", VER).replace("__CORE__", json.dumps(core)))
print("built", len(urls), "pages,", len(T), "tools")
