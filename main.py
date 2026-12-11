import os
import json
import datetime
import urllib.request

API_KEY = os.environ.get("GEMINI_API_KEY", "").strip()
PAYPAL_USER = "abdelmounaimBhihi827"
PRICE = "19"

def call_ai(prompt):
    host = "https://aiplatform." + "googleapis.com"
    path = "/v1/publishers/google/models/gemini-2.5-flash:generateContent?key="
    url = host + path + API_KEY
    data = json.dumps({"contents": [{"role": "user", "parts": [{"text": prompt}]}]}).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        res = json.loads(resp.read().decode("utf-8"))
        return res["candidates"][0]["content"]["parts"][0]["text"]

def run_agents():
    os.makedirs("docs/products", exist_ok=True)
    
    # Agent 1: Niche Hunter
    niche = call_ai(
        "You are Agent 1 (Market Hunter). Pick ONE high-demand urgent business or marketing problem "
        "that small business owners pay to solve using AI prompts. Return ONLY a short English product title (max 6 words)."
    ).strip().replace('"', '')

    slug = "-".join(filter(None, "".join(c if c.isalnum() else "-" for c in niche.lower()).split("-")))[:50]

    # Agent 2: Product Architect
    pack_content = call_ai(
        f"You are Agent 2 (Prompt Architect). Create a high-value digital pack titled '{niche}' "
        "containing 5 sample preview AI Mega-Prompts with [BRACKETS] for customization. "
        "Format cleanly in HTML tags (<h3>, <p>, <pre>) without markdown backticks."
    )

    # Agent 3: Sales Copy & Landing Page Builder
    sales_pitch = call_ai(
        f"You are Agent 3 (Conversion Copywriter). Write a persuasive 3-sentence sales pitch and 4 bullet points "
        f"explaining how '{niche}' saves hours and boosts revenue. Return clean HTML only (<p>, <ul>, <li>)."
    )

    pp_host = "https://www." + "https://paypal.com"
    paypal_link = f"{pp_host}{PAYPAL_USER}/{PRICE}USD"

    product_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{niche} - Pro AI Prompt Vault</title>
<meta name="description" content="Download {niche} - Engineered AI Mega-Prompts for instant business growth.">
<style>
  body {{ font-family: system-ui, sans-serif; background: #f8fafc; color: #0f172a; margin: 0; padding: 20px; line-height: 1.6; }}
  .container {{ max-width: 760px; margin: 30px auto; background: #fff; padding: 32px; border-radius: 16px; box-shadow: 0 4px 20px rgba(0,0,0,0.06); }}
  .badge {{ display: inline-block; background: #dbeafe; color: #1d4ed8; padding: 4px 12px; border-radius: 99px; font-size: 13px; font-weight: 600; }}
  h1 {{ font-size: 28px; margin: 12px 0; }}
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
    <p style="margin-top:0;font-weight:600;">Get Full Lifetime Access + All 30 Engineered Mega-Prompts</p>
    <a class="btn" href="{paypal_link}" target="_blank">Buy Now via PayPal — ${PRICE}</a>
    <p style="font-size:12px;color:#64748b;margin-bottom:0;">Secure PayPal Checkout • Instant Delivery</p>
  </div>
  <div class="preview">
    <h2>Free Sample Preview (5 of 30 Prompts)</h2>
    {pack_content}
  </div>
</div>
</body>
</html>"""

    with open(f"docs/products/{slug}.html", "w", encoding="utf-8") as f:
        f.write(product_html)

    # Agent 4: Storefront & SEO Sitemap Updater
    catalog_file = "docs/catalog.json"
    catalog = json.load(open(catalog_file, "r", encoding="utf-8")) if os.path.exists(catalog_file) else []

    if not any(item["slug"] == slug for item in catalog):
        catalog.insert(0, {"title": niche, "slug": slug, "price": PRICE, "date": datetime.date.today().isoformat()})

    with open(catalog_file, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    cards = "".join([
        f'<div class="card"><h3>{i["title"]}</h3><p>Engineered AI Prompt System • ${i["price"]}</p>'
        f'<a href="products/{i["slug"]}.html">View Blueprint &rarr;</a></div>'
        for i in catalog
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
  <header><h1>AI Prompt Vault</h1><p>High-Conversion AI Systems & Mega-Prompts for Growth</p></header>
  <div class="grid">{cards}</div>
</div>
</body>
</html>"""

    with open("docs/index.html", "w", encoding="utf-8") as f:
        f.write(index_html)

    urls = "\n".join([f"  <url><loc>products/{i['slug']}.html</loc></url>" for i in catalog])
    sitemap_ns = "http://www." + "sitemaps.org/schemas/sitemap/0.9"
    with open("docs/sitemap.xml", "w", encoding="utf-8") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="{sitemap_ns}">\n{urls}\n</urlset>')

if __name__ == "__main__":
    run_agents()
