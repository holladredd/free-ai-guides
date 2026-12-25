# Rebuilds index.html and README.md from guides.json. Newest guide goes first in guides.json.
import json, html
G = json.load(open("guides.json"))
BASE = "https://holladredd.github.io/free-ai-guides"
cards = "\n".join(f'''<a class="g" id="{g["key"].lower()}" href="guides/{g["file"]}" download>
  <span class="k">{g["key"]}</span><b>{html.escape(g["title"])}</b>
  <small>{html.escape(g["video"])} · {g["pages"]} pages · PDF</small><span class="dl">Download ↓</span></a>''' for g in G)
open("index.html", "w").write(f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Free AI Guides for Students · @official_dredd</title>
<meta name="description" content="Free PDF guides from the @official_dredd TikTok videos: one free AI tool for students every day.">
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#0d0f16;color:#f6f3ec;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
main{{max-width:640px;margin:0 auto;padding:36px 18px 60px}}
h1{{font-size:32px;line-height:1.1;margin:10px 0 8px}}h1 span{{color:#f2b134}}
.tag{{display:inline-block;background:#f2b134;color:#16171c;font-weight:800;padding:4px 12px;border-radius:8px;font-size:14px}}
p{{color:#c9cbd3;line-height:1.5}}
.g{{display:block;position:relative;background:#1b1e29;border:1px solid #2a2e3d;border-radius:16px;padding:16px 16px 16px;margin:12px 0;color:inherit;text-decoration:none}}
.g:target{{border-color:#f2b134;box-shadow:0 0 0 3px rgba(242,177,52,.35)}}
.g b{{display:block;font-size:18px;margin:8px 0 4px;padding-right:124px}}.g small{{color:#9a9eac}}
.k{{font-size:12px;font-weight:800;letter-spacing:.06em;color:#f2b134}}
.dl{{position:absolute;right:14px;top:50%;transform:translateY(-50%);background:#f2b134;color:#16171c;font-weight:800;padding:9px 12px;border-radius:10px;font-size:14px}}
footer{{color:#777;font-size:13px;margin-top:30px}}
</style></head><body><main>
<span class="tag">FREE · NO SIGN-UP</span>
<h1>Free AI guides <span>for students</span></h1>
<p>Every guide from my TikTok videos, free to download. Find the word from the video and tap Download.</p>
{cards}
<footer>Follow @official_dredd on TikTok for a free AI tool every day. Each guide was checked against the tool's own website on the date printed inside it.</footer>
</main></body></html>''')
rows = "\n".join(f'| {g["key"]} | {g["title"]} | [Download](guides/{g["file"]}) |' for g in G)
open("README.md", "w").write(f'''# Free AI guides for students

Free PDF guides from the **@official_dredd** TikTok videos: one free AI tool for students every day.

**Easiest way to download:** {BASE}

| Word from the video | Guide | PDF |
|---|---|---|
{rows}

Each guide was checked against the tool's own website on the date printed inside it.
''')
print("built", len(G), "guides")
