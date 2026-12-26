"""Renders the 1200x630 share images into /og. Needs Playwright.
Run from the repo root:  python3 src/make_og.py
"""
import asyncio, json, os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from illus import illus
from guides import GUIDES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open(os.path.join(ROOT, "src/categories.json"), encoding="utf-8"))
T = json.load(open(os.path.join(ROOT, "src/tools.json"), encoding="utf-8"))
LOGO = '<svg viewBox="0 0 40 40" width="64" height="64"><rect width="40" height="40" rx="11" fill="#0f6e56"/><circle cx="19" cy="21" r="11.5" fill="none" stroke="#fff" stroke-width="2.6"/><path d="M24.5 15.5 20.6 22.6 13.5 26.5 17.4 19.4z" fill="#fff"/><path d="M24.5 15.5 17.4 19.4 20.6 22.6z" fill="#ff6b5b"/><circle cx="19" cy="21" r="1.6" fill="#0f6e56"/><path d="M32 3.5l1.3 3.2 3.2 1.3-3.2 1.3L32 12.5l-1.3-3.2-3.2-1.3 3.2-1.3z" fill="#ffc85a"/></svg>'

def page(title, sub, cid, h, tag):
    e = html.escape
    return f"""<!DOCTYPE html><html dir="rtl" lang="he"><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0}}
body{{width:1200px;height:630px;font-family:"Open Sans","DejaVu Sans",sans-serif;background:hsl({h} 85% 96%);display:grid;grid-template-columns:1fr 540px;align-items:center;gap:40px;padding:56px 64px;color:#1b2326}}
.brand{{display:flex;align-items:center;gap:16px;font-size:40px;font-weight:800;color:#1b2326}}
.brand em{{font-style:normal;color:#0f6e56}}
.tag{{display:inline-block;margin-top:36px;background:#fff;border-radius:40px;padding:8px 22px;font-size:26px;color:hsl({h} 55% 32%);font-weight:700}}
h1{{font-size:{64 if len(title) < 26 else 54}px;line-height:1.1;font-weight:800;margin-top:18px}}
p{{font-size:28px;color:#4d5a5f;margin-top:18px;line-height:1.35}}
.url{{font-size:24px;color:#0f6e56;margin-top:28px;font-weight:700;direction:ltr;text-align:right}}
svg.ill{{width:540px;height:270px;border-radius:28px;box-shadow:0 20px 40px -24px rgba(0,0,0,.35)}}
</style></head><body>
<div><div class="brand">{LOGO}<span>מצפן <em>AI</em></span></div>
<div class="tag">{e(tag)}</div><h1>{e(title)}</h1><p>{e(sub)}</p><div class="url">ofirzohar10.github.io</div></div>
<div>{illus(cid, h)}</div></body></html>"""

JOBS = [("home", page("כל כלי ה-AI הטובים, במקום אחד", f"{len(T)} כלים ב-{len(C)} קטגוריות, בעברית, עם סינון לכלים חינמיים", "assistants", 160, "המדריך לכלי בינה מלאכותית")),
        ("guides", page("מדריכי AI בעברית", "מדריכים קצרים ומעשיים לעבודה עם כלי בינה מלאכותית", "learning", 95, "מדריכים"))]
JOBS.append(("services", page("אתר ו-AI לעסק שלך", "בניית אתרים, הטמעת כלי AI וסדנאות לעסקים קטנים, בעברית ובשפה פשוטה", "websites", 212, "שירותים לעסקים")))
JOBS.append(("prompts", page("מחולל פרומפטים", "בוחרים משימה, ממלאים פרטים ומקבלים שאלה מושלמת לכל כלי AI", "writing", 340, "חינם ובעברית")))
JOBS.append(("news", page("חדש ב-AI", "העדכונים החשובים בכלי הבינה המלאכותית, בקצרה ובעברית", "automation", 125, "מתעדכן כל הזמן")))
for c in C:
    n = sum(1 for t in T if t["cat"] == c["id"])
    JOBS.append((c["id"], page(c["h1"], f'{n} הכלים הטובים ביותר, עם המלצה ותווית חינם ועברית', c["id"], c["h"], c["name"])))
for g in GUIDES:
    JOBS.append(("guide-" + g["id"], page(g["title"], g["short"], g["illus"][0], g["illus"][1], "מדריך")))

async def main():
    from playwright.async_api import async_playwright
    os.makedirs(os.path.join(ROOT, "og"), exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1200, "height": 630})
        for name, doc in JOBS:
            await pg.set_content(doc)
            await pg.screenshot(path=os.path.join(ROOT, "og", name + ".png"))
        # app icons
        os.makedirs(os.path.join(ROOT, "icons"), exist_ok=True)
        mark = LOGO.replace('width="64" height="64"', 'width="100%" height="100%"')
        for name, size, pad, rx in [("icon-192", 192, 0, 0), ("icon-512", 512, 0, 0), ("apple-touch-icon", 180, 0, 0)]:
            await pg.set_viewport_size({"width": size, "height": size})
            await pg.set_content(f'<body style="margin:0;background:transparent">{mark}</body>')
            await pg.screenshot(path=os.path.join(ROOT, "icons", name + ".png"), omit_background=(name != "apple-touch-icon"))
        await pg.set_viewport_size({"width": 512, "height": 512})
        await pg.set_content(f'<body style="margin:0;background:#0f6e56;display:grid;place-items:center;height:512px"><div style="width:330px;height:330px">{mark}</div></body>')
        await pg.screenshot(path=os.path.join(ROOT, "icons", "icon-maskable-512.png"))
        await b.close()
    print("rendered", len(JOBS), "images + icons")

asyncio.run(main())
