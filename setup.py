import os

os.makedirs(".github/workflows", exist_ok=True)
os.makedirs("docs/products", exist_ok=True)

main_code = '''import os
import json
import datetime
import urllib.request
import urllib.parse

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
PAYPAL_USER = "abdelmounaimBhihi827"
PRICE = "19"

def call_ai(prompt):
    url = f"https://googleapis.com{API_KEY}"
    data = json.dumps({"contents": [{"parts": [{"text": prompt}]}]}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        return res["candidates"][0]["content"]["parts"][0]["text"]

def run_agents():
    # Agent 1: Niche Hunter
    niche = call_ai(
        "You are Agent 1 (Market Hunter). Pick ONE high-demand, urgent business or marketing problem "
        "that small business owners pay to solve using AI prompts. Return ONLY a short English product title (max 6 words)."
    ).strip().replace('"', '')

    slug = "".join(c if c.isalnum() else "-" for c in niche.lower()).strip("-")
    slug = "-".join(filter(None, slug.split("-")))[:50]

    # Agent 2: Product Architect
    pack_content = call_ai(
        f"You are Agent 2 (Prompt Architect). Create a high-value digital pack titled '{niche}' "
        "containing 15 deeply engineered, ready-to-use AI Mega-Prompts with [BRACKETS] for customization. "
        "Format cleanly in HTML tags (<h3>, <p>, <pre>) without markdown backticks."
    )

    # Agent 3: Sales Copy & Landing Page Builder
    sales_pitch = call_ai(
        f"You are Agent 3 (Conversion Copywriter). Write a persuasive 3-sentence sales pitch and 4 bullet points "
        f"explaining how '{niche}' saves hours and boosts revenue. Return clean HTML only (<p>, <ul>, <li>)."
    )

    paypal_link = f"https://paypal.com{PAYPAL_USER}/{PRICE}USD"

    product_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{niche} - Pro AI Prompt Vault</title>
<meta name="description" content="Download {niche} - 15 Engineered AI Mega-Prompts for instant business growth.">
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background: #f8fafc; color: #0f172a; margin: 0; padding: 20px; line-height: 1.6; }}
  .container {{ max-width: 760px; margin: 30px auto; background: #ffffff; padding: 32px; border-radius: 16px; box-shadow: 0 4px 20px rgba(0,0,0,0.06); }}
  .badge {{ display: inline-block; background: #dbeafe; color: #1d4ed8; padding: 4px 12px; border-radius: 99px; font-size: 13px; font-weight: 600; }}
  h1 {{ font-size: 28px; margin: 12px 0; color: #0f172a; }}
  .cta-box {{ background: #f1f5f9; border: 2px solid #2563eb; padding: 24px; border-radius: 12px; text-align: center; margin: 28px 0; }}
  .btn {{ display: inline-block; background: #2563eb; color: #fff; text-decoration: none; padding: 14px 32px; border-radius: 10px; font-weight: 700; font-size: 18px; }}
  .preview {{ background: #f8fafc; padding: 20px; border-radius: 10px; border: 1px solid #e2e8f0; margin-top: 24px; }}
  pre {{ white-space: pre-wrap; background: #0f172a; color: #f8fafc; padding: 14px; border-radius: 8px; font-size: 13px; }}
</style>
</head>
<body>
<div class="container">
  <span class="badge">Instant Digital Download</span>
  <h1>{niche}</h1>
  {sales_pitch}
  <div class="cta-box">
    <p style="margin-top:0;font-weight:600;">Get Full Lifetime Access + All 15 Engineered Mega-Prompts</p>
    <a class="btn" href="{paypal_link}" target="_blank">Buy Now via PayPal — ${PRICE}</a>
    <p style="font-size:12px;color:#64748b;margin-bottom:0;">Secure PayPal Checkout • Instant Delivery</p>
  </div>
  <div class="preview">
    <h2>Included Prompt Blueprints</h2>
    {pack_content}
  </div>
</div>
</body>
</html>"""

    with open(f"docs/products/{slug}.html", "w", encoding="utf-8") as f:
        f.write(product_html)

    # Agent 4: Storefront & SEO Sitemap Updater
    catalog_file = "docs/catalog.json"
    catalog = []
    if os.path.exists(catalog_file):
        with open(catalog_file, "r", encoding="utf-8") as f:
            catalog = json.load(f)

    if not any(item["slug"] == slug for item in catalog):
        catalog.insert(0, {
            "title": niche,
            "slug": slug,
            "price": PRICE,
            "date": datetime.date.today().isoformat()
        })

    with open(catalog_file, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    cards = "".join([
        f'<div class="card"><h3>{item["title"]}</h3><p>Engineered AI Prompt System • ${item["price"]}</p>'
        f'<a href="products/{item["slug"]}.html">View Blueprint &rarr;</a></div>'
        for item in catalog
    ])

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI Prompt Vault — Automated Business Systems</title>
<style>
  body {{ font-family: system-ui, sans-serif; background: #f8fafc; color: #0f172a; margin: 0; padding: 20px; }}
  .wrap {{ max-width: 900px; margin: 20px auto; }}
  header {{ text-align: center; padding: 30px 0; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(260px, 1fr)); gap: 18px; }}
  .card {{ background: #fff; padding: 22px; border-radius: 14px; box-shadow: 0 2px 12px rgba(0,0,0,0.05); }}
  .card a {{ display: inline-block; margin-top: 10px; color: #2563eb; font-weight: 600; text-decoration: none; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <h1>AI Prompt Vault</h1>
    <p>High-Conversion AI Systems & Mega-Prompts for Growth</p>
  </header>
  <div class="grid">{cards}</div>
</div>
</body>
</html>"""

    with open("docs/index.html", "w", encoding="utf-8") as f:
        f.write(index_html)

    urls = "\\n".join([f"  <url><loc>products/{item['slug']}.html</loc></url>" for item in catalog])
    sitemap = f'<?xml version="1.0" encoding="UTF-8"?>\\n<urlset xmlns="http://sitemaps.org">\\n{urls}\\n</urlset>'
    with open("docs/sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap)

if __name__ == "__main__":
    run_agents()
'''

workflow_code = '''name: Autonomous 4-Agent Store

on:
  schedule:
    - cron: '0 */8 * * *'
  workflow_dispatch:

permissions:
  contents: write

jobs:
  build-and-publish:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Run 4 AI Agents
        env:
          GEMINI_API_KEY: ${{ secrets.GEMINI_API_KEY }}
        run: python main.py
      - name: Auto Commit & Deploy
        run: |
          git config user.name "AI-Agent-Bot"
          git config user.email "bot@https://github.com"
          git add docs/
          git commit -m "Auto-publish new AI prompt product" || exit 0
          git push
'''

with open("main.py", "w", encoding="utf-8") as f:
    f.write(main_code)

with open(".github/workflows/auto_store.yml", "w", encoding="utf-8") as f:
    f.write(workflow_code)

print("All 4 agents and GitHub Actions workflow created successfully!")
