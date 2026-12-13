"""Builds the site from src/tools.json and src/categories.json.
Run from the repo root:  python3 src/build.py
"""
import json, html, os
from urllib.parse import urlparse

SITE = "https://ofirzohar10.github.io"
UPDATED = "דצמבר 2026"
LASTMOD = "2026-12-13"
GOOGLE_VERIFY = "bjIS0KMdbDQUgFLEk7kL2SwrpO6dOImrn3WU7TO2WQE"
GA_ID = ""  # Google Analytics measurement ID, e.g. "G-XXXXXXX"

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "src/categories.json"), encoding="utf-8"))
T = json.load(open(os.path.join(ROOT, "src/tools.json"), encoding="utf-8"))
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

LOGO = '<svg viewBox="0 0 34 34" aria-hidden="true"><rect width="34" height="34" rx="9" fill="#ffb547"/><circle cx="17" cy="17" r="8" fill="none" stroke="#0f4c5c" stroke-width="3"/><path d="m17 11 2.6 6L17 23l-2.6-6z" fill="#ff6b5b"/></svg>'
FAVICON = "data:image/svg+xml," + LOGO.replace('"', "'").replace("#", "%23").replace("<", "%3C").replace(">", "%3E")

def head(title, desc, path, extra=""):
    url = SITE + path
    ga = ""
    if GA_ID:
        ga = f'''<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA_ID}');</script>'''
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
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
<link rel="icon" href="{FAVICON}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/style.css?v={LASTMOD}">
{ga}{extra}
</head>
<body>'''

def nav():
    return f'''<div class="wrap nav">
  <a class="logo" href="/">{LOGO}AI במקום אחד</a>
  <nav><a href="/#quiz">איזה כלי מתאים לי?</a><a href="/#all">כל הכלים</a></nav>
</div>'''

def card(t):
    c = CAT[t["cat"]]
    host = urlparse(t["url"]).netloc
    s = " ".join([t["name"], t["desc"], c["name"], c["alias"], "עברית" if t["hebrew"] else "", "חינם חינמי" if t["free"] else ""]).lower()
    tags = f'<span class="tag{" free" if t["free"] else ""}">{"יש גרסה חינמית" if t["free"] else "בתשלום"}</span>'
    if t["hebrew"]:
        tags += '<span class="tag he">עובד בעברית</span>'
    pick = '<span class="pick">הבחירה שלנו</span>' if t.get("pick") else ""
    return f'''<article class="card{" top" if t.get("pick") else ""}" data-s="{e(s)}" data-f="{int(t["free"])}" data-he="{int(t["hebrew"])}" data-p="{int(bool(t.get("pick")))}">
<h3><span class="av">{e(t["name"][0])}<img src="https://www.google.com/s2/favicons?domain={e(host)}&amp;sz=64" alt="" loading="lazy" onerror="this.remove()"></span>{e(t["name"])}{pick}</h3>
<p>{e(t["desc"])}</p>
<div class="tags">{tags}</div>
<a class="go" href="{e(t["url"])}" target="_blank" rel="noopener">לאתר של {e(t["name"])} ←</a>
</article>'''

def section(c, link=True):
    ts = [t for t in T if t["cat"] == c["id"]]
    title = f'<a href="/{c["id"]}/">{e(c["name"])}</a>' if link else e(c["name"])
    more = f'<a class="more" href="/{c["id"]}/">לדף הקטגוריה ←</a>' if link else ""
    return f'''<section class="cat c" style="--h:{c["h"]}" data-c="{c["id"]}" id="{c["id"]}">
<div class="cat-h">{icon(c["id"])}<h2>{title}</h2><p>{e(c["desc"])}</p>{more}</div>
<div class="grid">{"".join(card(t) for t in ts)}</div>
</section>'''

def tiles(exclude=None):
    out = []
    for c in C:
        if c["id"] == exclude: continue
        n = sum(1 for t in T if t["cat"] == c["id"])
        out.append(f'<a class="tile" style="--h:{c["h"]}" href="/{c["id"]}/"><b>{e(c["name"])}</b><span>{n} כלים</span></a>')
    return "".join(out)

def bar(current=None, search=True):
    chips = f'<a href="/#all"{" aria-current=page" if current is None else ""}>הכול</a>' + "".join(
        f'<a class="c" style="--h:{c["h"]}" href="/{c["id"]}/"{" aria-current=page" if current == c["id"] else ""}><i></i>{e(c["name"])}</a>' for c in C)
    s = '''<label class="search"><svg viewBox="0 0 24 24" fill="none" stroke-width="2.4" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m20 20-4.8-4.8"/></svg>
<input id="q" type="search" placeholder="מה אתה צריך? למשל: מצגת, תמלול, אתר…" aria-label="חיפוש כלים" autocomplete="off"></label>''' if search else ""
    return f'''<div class="bar" id="all"><div class="wrap">
<div class="row">{s}<label class="chk"><input type="checkbox" id="fr"> רק חינמיים</label><label class="chk"><input type="checkbox" id="he"> רק בעברית</label></div>
<nav class="chips" aria-label="קטגוריות">{chips}</nav>
<div class="count" id="count"></div>
</div></div>'''

EMPTY = '<div class="empty" id="empty" hidden>לא מצאנו כלי שמתאים לחיפוש.<br><button id="reset" class="go" style="margin:14px auto 0;border:0;cursor:pointer;font:inherit;--a:var(--coral)">ניקוי החיפוש והסינון</button></div>'
NOTE = '<p class="note">התווית "עובד בעברית" מסמנת כלים שאפשר לכתוב להם בעברית ולקבל תוצאה טובה. התמיכה משתנה מכלי לכלי, ולכן כדאי לנסות בעצמכם.</p>'

def footer():
    return f'''<footer><div class="wrap">
<p><strong>AI במקום אחד</strong> · מדריך עצמאי בעברית, ללא קשר לחברות שמופיעות בו.</p>
<p>המידע נכון ל{UPDATED}. מחירים ותוכניות חינמיות משתנים לעיתים קרובות, לכן כדאי לבדוק באתר של כל כלי לפני הרשמה.</p>
</div></footer>
<script src="/assets/app.js?v={LASTMOD}"></script>
</body>
</html>
'''

def home():
    qcats = json.dumps([{"id": c["id"], "h": c["h"], "name": c["name"], "ask": ASK[c["id"]]} for c in C], ensure_ascii=False)
    return head("AI במקום אחד: כל כלי הבינה המלאכותית הטובים לפי קטגוריות",
                "מדריך בעברית לכלי הבינה המלאכותית הטובים ביותר, לפי קטגוריות: מצגות, בניית אתרים, תמונות, וידאו, תכנות ועוד. שאלון שממליץ על הכלי המתאים, וסינון לכלים חינמיים ובעברית.", "/") + f'''
<header class="hero">
{nav()}
<div class="wrap intro">
  <div>
    <h1>הכלי הנכון לכל משימה, <span>בלי לחפש בעשרות אתרים</span></h1>
    <p>ריכזנו את כלי הבינה המלאכותית הטובים ביותר היום, מסודרים לפי מה שצריך לעשות. בוחרים קטגוריה, מחפשים לפי צורך, או עונים על שלוש שאלות ומקבלים המלצה.</p>
  </div>
  <nav class="tiles" aria-label="קטגוריות">{tiles()}</nav>
</div>
</header>

<section class="wrap quiz" id="quiz">
<div class="qbox">
  <div class="qhead"><h2>איזה כלי מתאים לי?</h2><p>שלוש שאלות קצרות, והמלצה אישית בסוף.</p></div>
  <div id="qbody" aria-live="polite"></div>
</div>
<script type="application/json" id="qcats">{qcats}</script>
</section>

{bar()}
<main class="wrap">
{"".join(section(c) for c in C)}
{EMPTY}
{NOTE}
</main>
''' + footer()

def cat_page(c):
    n = sum(1 for t in T if t["cat"] == c["id"])
    title = f'{c["h1"]}: {n} הכלים הטובים ביותר ב-2026 | AI במקום אחד'
    desc = c["intro"][:155]
    return head(title, desc, f'/{c["id"]}/') + f'''
<header class="hero c" style="--h:{c["h"]}">
{nav()}
<div class="wrap intro solo">
  <div>
    <div class="crumb"><a href="/">ראשי</a> › {e(c["name"])}</div>
    <h1>{e(c["h1"])}</h1>
    <p>{e(c["intro"])}</p>
  </div>
  {icon(c["id"], 'class="hero-ico"')}
</div>
</header>
{bar(c["id"], search=False)}
<main class="wrap">
{section(c, link=False)}
{EMPTY}
{NOTE}
<div class="others"><h2>קטגוריות נוספות</h2><div class="tiles">{tiles(c["id"])}</div></div>
</main>
''' + footer()

def write(path, s):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

def notfound():
    return head("הדף לא נמצא | AI במקום אחד", "הדף שחיפשת לא קיים. חזרו לדף הבית של AI במקום אחד ומצאו את כלי ה-AI שאתם צריכים.", "/404.html", '<meta name="robots" content="noindex">') + f'''
<header class="hero">
{nav()}
<div class="wrap intro">
  <div>
    <h1>אופס, <span>הדף הזה לא קיים</span></h1>
    <p>ייתכן שהקישור ישן או שנפלה טעות בכתובת. אפשר לחזור לדף הבית, או לבחור ישר קטגוריה:</p>
    <p><a class="go" style="--a:var(--sun);color:#3b2500" href="/">לדף הבית ←</a></p>
  </div>
  <nav class="tiles" aria-label="קטגוריות">{tiles()}</nav>
</div>
</header>
''' + footer()

write("404.html", notfound())
write("index.html", home())
for c in C:
    write(f'{c["id"]}/index.html', cat_page(c))
urls = [SITE + "/"] + [f'{SITE}/{c["id"]}/' for c in C]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
      "".join(f"  <url><loc>{u}</loc><lastmod>{LASTMOD}</lastmod></url>\n" for u in urls) + "</urlset>\n")
print("built", len(urls), "pages,", len(T), "tools")
