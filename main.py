import os, json, random, datetime

PAYPAL_USER = "abdelmounaimBhihi827"
PRICE = "19"
LT, GT = chr(60), chr(62)

def tag(name, attrs="", inner=None):
    a = f" {attrs}" if attrs else ""
    if inner is None:
        return f"{LT}{name}{a}{GT}"
    return f"{LT}{name}{a}{GT}{inner}{LT}/{name}{GT}"

NICHES = [
    ("E-Commerce Store Owners", "Recover Abandoned Carts & Boost Conversions", "E-Commerce", "#2563eb", "#06b6d4", "M3 3h2l.4 2M7 13h10l4-8H5.4M7 13L5.4 5M7 13l-2.29 2.29c-.63.63-.18 1.71.71 1.71H17m0 0a2 2 0 100 4 2 2 0 000-4zm-8 2a2 2 0 11-4 0 2 2 0 014 0z"),
    ("Real Estate Agents", "Close High-Ticket Property Leads & Listings", "Real Estate", "#059669", "#10b981", "M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6"),
    ("SaaS Founders", "Reduce Churn & Automate Cold B2B Outreach", "B2B SaaS", "#7c3aed", "#ec4899", "M13 10V3L4 14h7v7l9-11h-7z"),
    ("YouTube Creators & Podcasters", "Write Viral Hooks & High-Retention Scripts", "Creator Media", "#dc2626", "#f97316", "M15 10l4.55-2.28A1 1 0 0121 8.62v6.76a1 1 0 01-1.45.9L15 14M5 18h8a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v8a2 2 0 002 2z"),
    ("Dental & Medical Clinics", "Attract High-Value Local Patients via Ads", "Healthcare", "#0284c7", "#38bdf8", "M4.32 6.32a4.5 4.5 0 000 6.36L12 20.36l7.68-7.68a4.5 4.5 0 00-6.36-6.36L12 7.64l-1.32-1.32a4.5 4.5 0 00-6.36 0z"),
    ("Consultants & Coaches", "Sell High-Ticket Packages via LinkedIn & Email", "Consulting", "#d97706", "#f59e0b", "M21 13.26A23.93 23.93 0 0112 15c-3.18 0-6.22-.62-9-1.74M16 6V4a2 2 0 00-2-2h-4a2 2 0 00-2 2v2m4 6h.01M5 20h14a2 2 0 002-2V8a2 2 0 00-2-2H5a2 2 0 00-2 2v10a2 2 0 002 2z"),
    ("Restaurant & Cafe Owners", "Increase Foot Traffic & Repeat Delivery Orders", "Hospitality", "#ea580c", "#facc15", "M12 8c-1.66 0-3 .9-3 2s1.34 2 3 2 3 .9 3 2-1.34 2-3 2m0-8c1.11 0 2.08.4 2.6 1M12 8V7m0 1v8m0 0v1m0-1c-1.11 0-2.08-.4-2.6-1M21 12a9 9 0 11-18 0 9 9 0 0118 0z"),
    ("Fitness Trainers & Gyms", "Convert Trial Members into Long-Term Plans", "Fitness", "#16a34a", "#84cc16", "M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"),
    ("Digital Marketing Agencies", "Automate Client Reporting & High-ROI Ads", "Agencies", "#4f46e5", "#818cf8", "M9 19v-6a2 2 0 00-2-2H5a2 2 0 00-2 2v6a2 2 0 002 2h2a2 2 0 002-2zm0 0V9a2 2 0 012-2h2a2 2 0 012 2v10m-6 0a2 2 0 002 2h2a2 2 0 002-2m0 0V5a2 2 0 012-2h2a2 2 0 012 2v14a2 2 0 01-2 2h-2a2 2 0 01-2-2z"),
    ("Amazon FBA Sellers", "Rank Product Listings #1 & Beat Competitors", "Amazon FBA", "#0d9488", "#2dd4bf", "M20 7l-8-4-8 4m16 0l-8 4m8-4v10l-8 4m0-10L4 7m8 4v10M4 7v10l8 4")
]

FRAMEWORKS = [
    ("The PAS Conversion Engine", "Problem-Agitation-Solution psychological trigger framework"),
    ("The Hormozi Value Stack", "Irresistible offer creation with zero-risk guarantee framing"),
    ("The AIDA Viral Hook Matrix", "Attention-Interest-Desire-Action multi-channel sequence"),
    ("The Socratic Sales Closer", "Objection-handling conversational script for high-ticket deals"),
    ("The 80/20 Authority Builder", "Deep educational authority positioning that builds instant trust")
]

CSS = """*{box-sizing:border-box}body{font-family:system-ui,-apple-system,sans-serif;margin:0;background:#f8fafc;color:#0f172a;line-height:1.5}
.nav{background:rgba(255,255,255,.92);backdrop-filter:blur(10px);border-bottom:1px solid #e2e8f0;padding:14px 20px;position:sticky;top:0;z-index:20}
.nav-in{max-width:1040px;margin:0 auto;display:flex;justify-content:space-between;align-items:center}
.brand{font-weight:900;font-size:19px;background:linear-gradient(135deg,#2563eb,#7c3aed);-webkit-background-clip:text;-webkit-text-fill-color:transparent;text-decoration:none}
.pill{background:#dcfce7;color:#166534;font-size:12px;font-weight:800;padding:5px 12px;border-radius:99px;text-decoration:none}
.mesh{background:linear-gradient(-45deg,#dbeafe,#f3e8ff,#ccfbf1,#fef3c7);background-size:400% 400%;animation:flow 12s ease infinite;padding:52px 20px 44px;text-align:center;border-bottom:1px solid #e2e8f0}
@keyframes flow{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
.mesh h1{font-size:34px;font-weight:900;margin:0 0 10px;letter-spacing:-.02em}
.mesh p{font-size:16px;color:#334155;max-width:580px;margin:0 auto 22px}
.search{max-width:440px;width:100%;padding:14px 18px;border-radius:14px;border:2px solid #cbd5e1;font-size:15px;outline:none;box-shadow:0 8px 20px rgba(0,0,0,.05)}
.wrap{max-width:1040px;margin:32px auto;padding:0 18px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(290px,1fr));gap:20px}
.card{background:#fff;border-radius:20px;overflow:hidden;border:1px solid #e2e8f0;box-shadow:0 8px 20px rgba(15,23,42,.05);display:flex;flex-direction:column;transition:transform .2s}
.card:hover{transform:translateY(-4px)}
.banner{padding:18px;color:#fff;display:flex;justify-content:space-between;align-items:center}
.ico{width:42px;height:42px;background:rgba(255,255,255,.22);border-radius:12px;display:flex;align-items:center;justify-content:center}
.tag{font-size:11px;font-weight:800;background:rgba(0,0,0,.22);padding:4px 10px;border-radius:99px}
.price{font-size:15px;font-weight:900;background:#fff;color:#0f172a;padding:4px 10px;border-radius:8px}
.cbody{padding:20px;flex:1;display:flex;flex-direction:column;justify-content:space-between}
.cbody h3{margin:0 0 8px;font-size:19px}.cbody p{margin:0 0 18px;font-size:14px;color:#475569}
.btn{display:block;text-align:center;color:#fff;text-decoration:none;padding:13px;border-radius:12px;font-weight:800;font-size:14px}
.box{max-width:780px;margin:0 auto;background:#fff;border-radius:22px;padding:30px;box-shadow:0 16px 36px rgba(15,23,42,.07);text-align:left}
.cta{background:#f8fafc;border:2px solid #2563eb;border-radius:16px;padding:24px;text-align:center;margin:22px 0}
.pcard{background:#fff;border:1px solid #e2e8f0;border-radius:16px;padding:20px;margin-bottom:16px}
pre{white-space:pre-wrap;background:#0f172a;color:#f8fafc;padding:14px;border-radius:10px;font-size:13px}
footer{text-align:center;padding:30px;color:#64748b;font-size:13px;border-top:1px solid #e2e8f0;margin-top:40px}"""
def svg(d, s=22):
    p = tag("path", f'd="{d}"')
    return tag("svg", f'width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"', p)

def page_wrap(title_txt, body_txt):
    head = tag("head", "", tag("meta", 'charset="UTF-8"') + tag("meta", 'name="viewport" content="width=device-width,initial-scale=1"') + tag("title", "", title_txt) + tag("style", "", CSS))
    return f"{LT}!DOCTYPE html{GT}" + tag("html", 'lang="en"', head + tag("body", "", body_txt))

def run_agents():
    os.makedirs("docs/products", exist_ok=True)
    cat_file = "docs/catalog.json"
    raw = json.load(open(cat_file, "r", encoding="utf-8")) if os.path.exists(cat_file) else []
    seen, catalog = set(), []
    for x in raw:
        if x["title"] not in seen:
            seen.add(x["title"])
            catalog.append(x)

    avail = [n for n in NICHES if f"AI Growth Vault for {n[0]}" not in seen]
    target, goal, ind, c1, c2, ic = random.choice(avail if avail else NICHES)
    title = f"AI Growth Vault for {target}"
    slug = "-".join(filter(None, "".join(c if c.isalnum() else "-" for c in title.lower()).split("-")))[:50]
    pp = "https://www." + "paypal.com" + f"/paypalme/{PAYPAL_USER}/{PRICE}USD"

    if title not in seen:
        catalog.insert(0, {"title": title, "slug": slug, "target": target, "goal": goal, "industry": ind, "c1": c1, "c2": c2, "ic": ic, "price": PRICE})

    lookup = {f"AI Growth Vault for {n[0]}": n for n in NICHES}
    cards = []
    for item in catalog:
        t_v, g_v, i_v, col1, col2, ic_v = lookup.get(item["title"], (item.get("target","Business"), item.get("goal","Scale Sales"), item.get("industry","Business"), "#2563eb", "#06b6d4", NICHES[0][5]))
        item.update({"target": t_v, "goal": g_v, "industry": i_v, "c1": col1, "c2": col2, "ic": ic_v})
        grad = f"linear-gradient(135deg,{col1},{col2})"

        p_blocks = "".join([
            tag("div", 'class="pcard"',
                tag("span", f'class="tag" style="background:{grad};color:#fff"', f"BLUEPRINT 0{k}") +
                tag("h3", "", fn) +
                tag("p", "", f"{fd} for {g_v.lower()}.") +
                tag("pre", "", f"Act as an elite {i_v} strategist. Help me {g_v.lower()} for [BUSINESS NAME] targeting [AUDIENCE] using {fn}. Output 5 hooks, full copy, and 3 objection closers."))
            for k, (fn, fd) in enumerate(FRAMEWORKS, 1)
        ])

        nav = tag("div", 'class="nav"', tag("div", 'class="nav-in"', tag("a", 'class="brand" href="../index.html"', "⚡ AI Prompt Vault") + tag("a", 'class="pill" href="../index.html"', "&larr; All Systems")))
        cta = tag("div", f'class="cta" style="border-color:{col1}"',
                  tag("div", 'style="font-size:34px;font-weight:900"', f"${PRICE} " + tag("small", 'style="font-size:14px;color:#64748b"', "USD • Lifetime Access")) +
                  tag("a", f'class="btn" style="background:{grad};margin-top:12px" href="{pp}" target="_blank"', "Unlock Full Vault via PayPal &rarr;") +
                  tag("div", 'style="margin-top:10px;font-size:12px;color:#475569"', "🔒 Official PayPal Checkout • Instant Delivery"))
        hero = tag("div", 'class="mesh"', tag("div", 'class="box"',
                   tag("span", f'class="tag" style="background:{grad};color:#fff"', f"{i_v} • 30 Mega-Prompts") +
                   tag("h1", "", item["title"]) +
                   tag("p", 'style="margin:0 0 18px;max-width:100%"', f"Deploy 30 engineered AI systems for {tag('b','',t_v)} to {tag('b','',g_v.lower())}.") + cta))
        body = nav + hero + tag("div", 'class="wrap"', tag("h2", "", "Free Sample Preview (5 of 30 Blueprints)") + p_blocks) + tag("footer", "", f"&copy; {datetime.date.today().year} AI Prompt Vault")

        with open(f"docs/products/{item['slug']}.html", "w", encoding="utf-8") as f:
            f.write(page_wrap(item["title"], body))

        banner = tag("div", f'class="banner" style="background:{grad}"',
                     tag("div", 'style="display:flex;align-items:center;gap:10px"', tag("div", 'class="ico"', svg(ic_v)) + tag("span", 'class="tag"', i_v)) +
                     tag("span", 'class="price"', f"${item['price']}"))
        cbody = tag("div", 'class="cbody"', tag("div", "", tag("h3", "", item["title"]) + tag("p", "", g_v)) + tag("a", f'class="btn" style="background:{grad}" href="products/{item["slug"]}.html"', "Explore Blueprints &rarr;"))
        cards.append(tag("div", f'class="card" data-s="{item["title"].lower()} {i_v.lower()}"', banner + cbody))

    with open(cat_file, "w", encoding="utf-8") as f:
        json.dump(catalog, f, indent=2)

    nav_m = tag("div", 'class="nav"', tag("div", 'class="nav-in"', tag("span", 'class="brand"', "⚡ AI Prompt Vault") + tag("span", 'class="pill"', f"● {len(catalog)} Live Systems")))
    search_inp = tag("input", 'id="q" class="search" onkeyup="f()" placeholder="Search industry (e.g. Real Estate, SaaS, Amazon)..."')
    hero_m = tag("div", 'class="mesh"', tag("h1", "", "Engineered AI Systems for Business Growth") + tag("p", "", "Copy-and-paste 30-prompt architectures with custom industry frameworks to automate sales and marketing.") + search_inp)
    js = tag("script", "", 'function f(){const v=document.getElementById("q").value.toLowerCase();document.querySelectorAll(".card").forEach(e=>e.style.display=e.dataset.s.includes(v)?"flex":"none")}')
    idx_body = nav_m + hero_m + tag("div", 'class="wrap"', tag("div", 'class="grid"', "".join(cards))) + tag("footer", "", f"&copy; {datetime.date.today().year} AI Prompt Vault • Instant PayPal Delivery") + js

    with open("docs/index.html", "w", encoding="utf-8") as f:
        f.write(page_wrap("AI Prompt Vault — Vibrant Growth Systems", idx_body))
        base_site = "https://mounaimbh1." + "github.io/Setup-/"
    urls = "\n".join([f"  {tag('url', '', tag('loc', '', base_site + 'products/' + i['slug'] + '.html'))}" for i in catalog])

    ns = "http://www." + "sitemaps.org/schemas/sitemap/0.9"
    with open("docs/sitemap.xml", "w", encoding="utf-8") as f:
        f.write(f'{LT}?xml version="1.0" encoding="UTF-8"?{GT}\n' + tag("urlset", f'xmlns="{ns}"', "\n" + urls + "\n"))

if __name__ == "__main__":
    run_agents()
