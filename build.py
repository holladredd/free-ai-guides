# Rebuilds the home page, one page per guide (/<key>/) and README.md from guides.json.
# Newest guide goes first in guides.json. Previews: page 1 of each PDF in previews/<file>.jpg.
import json, html, os
G = json.load(open("guides.json"))
BASE = "https://holladredd.github.io/free-ai-guides"
e = html.escape
CSS = """*{box-sizing:border-box}body{margin:0;background:#0d0f16;color:#f6f3ec;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}
main{max-width:640px;margin:0 auto;padding:30px 18px 60px}a{color:#f2b134}
h1{font-size:30px;line-height:1.12;margin:10px 0 10px}h1 span{color:#f2b134}
.tag{display:inline-block;background:#f2b134;color:#16171c;font-weight:800;padding:4px 12px;border-radius:8px;font-size:13px;letter-spacing:.04em}
p{color:#c9cbd3;line-height:1.55}footer{color:#777;font-size:13px;margin-top:34px;line-height:1.5}
.g{display:flex;gap:14px;align-items:center;background:#1b1e29;border:1px solid #2a2e3d;border-radius:16px;padding:12px;margin:12px 0;color:inherit;text-decoration:none}
.g img{width:64px;height:90px;object-fit:cover;object-position:top;border-radius:6px;flex:none;background:#fff}
.g b{display:block;font-size:17px;margin:4px 0 4px}.g small{color:#9a9eac}.g .go{margin-left:auto;color:#f2b134;font-size:24px;flex:none}
.k{font-size:12px;font-weight:800;letter-spacing:.06em;color:#f2b134}
.back{color:#9a9eac;text-decoration:none;font-size:14px}
.cover{display:block;width:100%;max-width:340px;margin:18px auto;border-radius:10px;box-shadow:0 20px 50px rgba(0,0,0,.5);background:#fff}
.btn{display:block;text-align:center;background:#f2b134;color:#16171c;font-weight:800;font-size:19px;padding:17px;border-radius:14px;text-decoration:none;margin:18px 0 8px}
.meta{text-align:center;color:#9a9eac;font-size:13px}
ul{padding-left:20px;line-height:1.7;color:#e3e1da}h2{font-size:18px;margin:26px 0 6px}"""
def page(title, desc, body, depth):
    up = "../" * depth
    return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)}</title>
<meta name="description" content="{e(desc)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<style>{CSS}</style></head><body><main>{body}
<footer>Follow @official_dredd on TikTok for a free AI tool every day. Each guide was checked against the tool's own website on the date printed inside it. Free plans and features can change.</footer>
</main></body></html>'''
for g in G:
    k = g["key"].lower(); stem = g["file"][:-4]; os.makedirs(k, exist_ok=True)
    nice = g["title"].split(":")[0].replace("/", "-") + " - free guide.pdf"
    items = "".join(f"<li>{e(i)}</li>" for i in g["inside"])
    body = f'''<a class="back" href="../">← All free guides</a><br><br><span class="tag">FREE GUIDE · {e(g["key"])}</span>
<h1>{e(g["title"])}</h1><p>{e(g["about"])}</p>
<a class="btn" href="../guides/{g["file"]}" download="{e(nice)}">Download the free guide ↓</a>
<div class="meta">PDF · {g["pages"]} pages · no sign-up</div>
<img class="cover" src="../previews/{stem}.jpg" alt="First page of the guide">
<h2>What's inside</h2><ul>{items}</ul>
<p>From the TikTok video: <b>{e(g["video"])}</b></p>
<a class="btn" href="../guides/{g["file"]}" download="{e(nice)}">Download the free guide ↓</a>'''
    open(f"{k}/index.html", "w").write(page(f'{g["title"]} · free guide', g["about"], body, 1))
cards = "\n".join(f'''<a class="g" href="{g["key"].lower()}/"><img src="previews/{g["file"][:-4]}.jpg" alt="">
<div><span class="k">{g["key"]}</span><b>{e(g["title"])}</b><small>{g["pages"]} pages · PDF</small></div><span class="go">›</span></a>''' for g in G)
open("index.html", "w").write(page("Free AI Guides for Students · @official_dredd",
  "Free PDF guides from the @official_dredd TikTok videos: one free AI tool for students every day.",
  f'''<span class="tag">FREE · NO SIGN-UP</span><h1>Free AI guides <span>for students</span></h1>
<p>Every guide from my TikTok videos. Tap the one from the video you watched to download it.</p>{cards}''', 0))
rows = "\n".join(f'| {g["key"]} | [{g["title"]}]({BASE}/{g["key"].lower()}/) | [PDF](guides/{g["file"]}) |' for g in G)
open("README.md", "w").write(f'''# Free AI guides for students

Free PDF guides from the **@official_dredd** TikTok videos: one free AI tool for students every day.

**All guides:** {BASE}

| Word from the video | Guide page | PDF |
|---|---|---|
{rows}

Each guide was checked against the tool's own website on the date printed inside it.
''')
print("built home +", len(G), "guide pages")
