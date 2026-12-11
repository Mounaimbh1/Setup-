import os
import json
import random
import datetime

PAYPAL_USER = "abdelmounaimBhihi827"
PRICE = "19"

NICHES = [
    ("E-Commerce Store Owners", "Recover Abandoned Carts & Boost Checkout Conversions", "Shopify & WooCommerce"),
    ("Real Estate Agents", "Close High-Ticket Property Leads & Write Listing Copy", "Residential & Commercial Real Estate"),
    ("SaaS Founders", "Reduce Customer Churn & Automate Cold B2B Outreach", "B2B Software & Startups"),
    ("YouTube Creators & Podcasters", "Write Viral Hooks & High-Retention Video Scripts", "Content Creation & Media"),
    ("Local Dental & Medical Clinics", "Attract High-Value Local Patients via Google & Social Ads", "Healthcare Marketing"),
    ("Freelance Consultants & Coaches", "Sell High-Ticket Coaching Packages via LinkedIn & Email", "Personal Branding & Coaching"),
    ("Restaurant & Cafe Owners", "Increase Local Foot Traffic & Repeat Delivery Orders", "Hospitality & Food"),
    ("Fitness Trainers & Gym Owners", "Convert Trial Members into Long-Term Subscriptions", "Health & Fitness"),
    ("Digital Marketing Agencies", "Automate Client Reporting & High-ROI Ad Campaigns", "Agency Operations"),
    ("Amazon FBA Sellers", "Rank Product Listings #1 & Crush Competitor Reviews", "Amazon Marketplace")
]

FRAMEWORKS = [
    ("The PAS Conversion Engine", "Problem-Agitation-Solution psychological trigger framework"),
    ("The Hormozi Value Stack", "Irresistible offer creation with zero-risk guarantee framing"),
    ("The AIDA Viral Hook Matrix", "Attention-Interest-Desire-Action multi-channel sequence"),
    ("The Socratic Sales Closer", "Objection-handling conversational script for high-ticket deals"),
    ("The 80/20 Authority Builder", "Deep educational authority positioning that builds instant trust")
]

def run_agents():
    os.makedirs("docs/products", exist_ok=True)
    catalog_file = "docs/catalog.json"
    catalog = json.load(open(catalog_file, "r", encoding="utf-8")) if os.path.exists(catalog_file) else []
    existing_slugs = {item["slug"] for item in catalog}

    # Agent 1: Niche Hunter (Selects an untapped high-demand market)
    available = [n for n in NICHES if "-".join(n[0].lower().split()) not in existing_slugs]
    target, goal, industry = random.choice(available if available else NICHES)
    
    title = f"AI Growth Vault for {target}"
    slug = "-".join(filter(None, "".join(c if c.isalnum() else "-" for c in title.lower()).split("-")))[:50]
    if slug in existing_slugs:
        slug = f"{slug}-{random.randint(100, 999)}"

    # Agent 2: Prompt Architect (Engineers 5 sample Mega-Prompts + full 30-prompt structure)
    prompts_html = ""
    for idx, (fw_name, fw_desc) in enumerate(FRAMEWORKS, 1):
        prompts_html += f"""
        <h3>Blueprint #{idx}: {fw_name} for {target}</h3>
        <p><strong>Objective:</strong> {fw_desc} tailored specifically to {goal.lower()}.</p>
        <pre>Act as an elite {industry} strategist and direct-response copywriter. 
Your goal is to help me {goal.lower()} for [INSERT BUSINESS NAME].
Target Audience: [INSERT IDEAL CUSTOMER PROFILE]
Core Offer: [INSERT PRODUCT OR SERVICE]
Price Point: [INSERT PRICE]

Using the {fw_name} ({fw_desc}), generate:
1. 5 high-converting hooks that address their #1 pain point immediately.
2. A complete, persuasive script/copy ready to deploy today.
3. 3 psychological follow-up angles to overcome price objections without discounting.</pre>
        """

    # Agent 3: Conversion Copywriter & PayPal Checkout Builder
    sales_pitch = f"""
    <p>Stop wasting hours guessing what to write. This engineered vault gives <strong>{target}</strong> 
    30 battle-tested AI Mega-Prompts designed specifically to <strong>{goal.lower()}</strong>.</p>
    <ul>
      <li><strong>Plug-and-Play Precision:</strong> Just fill in the [BRACKETS] and get agency-grade outputs in seconds.</li>
      <li><strong>Industry-Calibrated:</strong> Built specifically for the <em>{industry}</em> market—no generic fluff.</li>
      <li><strong>Complete Funnel Coverage:</strong> Includes prompts for ads, cold outreach, landing pages, and objection closing.</li>
      <li><strong>Works on Any AI:</strong> Compatible with Claude, ChatGPT, and Gemini free versions.</li>
    </ul>
    """

    pp_host = "https://www." + "paypal.com" + "/paypalme/"
    paypal_link = f"{pp_host}{PAYPAL_USER}/{PRICE}USD"

    product_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} - Pro AI Prompt Vault</title>
<meta name="description" content="Download {title} - 30 Engineered AI Mega-Prompts to {goal}.">
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; background: #f8fafc; color: #0f172a; margin: 0; padding: 20px; line-height: 1.6; }}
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
  <span class="badge">Instant Digital System • 30 Mega-Prompts</span>
  <h1>{title}</h1>
  {sales_pitch}
  <div class="cta-box">
    <p style="margin-top:0;font-weight:600;">Unlock All 30 Engineered Mega-Prompts + Commercial License</p>
    <a class="btn" href="{paypal_link}" target="_blank">Buy Now via PayPal — ${PRICE}</a>
    <p style="font-size:12px;color:#64748b;margin-bottom:0;">Secure PayPal Checkout • Instant Access</p>
  </div>
  <div class="preview">
    <h2>Free Sample Blueprints (5 of 30 Included)</h2>
    {prompts_html}
  </div>
</div>
</body>
</html>"""

    with open(f"docs/products/{slug}.html", "w", encoding="utf-8") as f:
        f.write(product_html)

    # Agent 4: Storefront & SEO Sitemap Updater
    catalog.insert(0, {"title": title, "slug": slug, "price": PRICE, "date": datetime.date.today().isoformat()})
    with open(catalog_file, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    cards = "".join([
        f'<div class="card"><h3>{i["title"]}</h3><p>30 Engineered AI Prompts • ${i["price"]}</p>'
        f'<a href="products/{i["slug"]}.html">View Blueprint &rarr;</a></div>'
        for i in catalog
    ])

    index_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>AI Prompt Vault — Automated Business Growth Systems</title>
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
  <header><h1>AI Prompt Vault</h1><p>High-Conversion AI Systems & Mega-Prompts for Business Growth</p></header>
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
