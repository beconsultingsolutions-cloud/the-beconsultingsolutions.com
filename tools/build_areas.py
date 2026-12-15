"""Builds the BECS regional landing pages (static HTML, no scripts) into deploy/areas/.

Run: python3 build_areas.py /home/claude/the-beconsultingsolutions.com/deploy
Content rules (BECS AI Operating Standard): no invented clients, stats, reviews or addresses.
"""
import html, json, sys, pathlib

ROOT = pathlib.Path(sys.argv[1])
SITE = "https://thebeconsultingsolution.com"
DS = "/_ds/becs-design-website-rebuild-24a10704-a098-4bc3-ac75-cb3e143e984e"
BIZ = SITE + "/#business"
PHONE_TEL, PHONE = "+1-224-306-7126", "224.306.7126"
TODAY = "2026-12-14"

PRICES = ("Engagements start with the P.E.S. Reality Check at $497. Foundation Builder is $2,497 and "
          "the P.E.S. Business Launch is $5,495. The 45-minute discovery call is free.")

AREAS = [
  {
    "slug": "northwest-suburbs-lake-county",
    "name": "Chicago's Northwest Suburbs & Lake County",
    "short": "Northwest Suburbs & Lake County",
    "title": "Business Consultant in Lake County & the Northwest Suburbs, IL",
    "desc": "Business systems and fractional COO help for owners in Lake County and Chicago's northwest suburbs. Based in Wauconda, IL. In person or virtual. Free 45-minute discovery call.",
    "eyebrow": "Home base · Wauconda, IL",
    "h1": "Lake County & the <em>northwest suburbs</em>",
    "lede": "The B.E. Consulting Solutions is based in Wauconda. If you run a business between Barrington and Gurnee, we can sit at the same table, walk your shop floor and fix what's slowing you down.",
    "chips": ["In person", "Virtual", "Central Time"],
    "places": ["Wauconda", "Barrington", "Lake Zurich", "Mundelein", "Libertyville", "Grayslake", "Gurnee", "Waukegan", "Palatine", "Arlington Heights", "Schaumburg", "Crystal Lake", "McHenry"],
    "area_schema": [{"@type": "AdministrativeArea", "name": "Lake County, Illinois"}, {"@type": "AdministrativeArea", "name": "McHenry County, Illinois"}, {"@type": "AdministrativeArea", "name": "Northwest suburbs of Chicago, Illinois"}],
    "why": [
      ("Local, not remote-only", "Meetings in person at your business or a coffee shop nearby, with virtual check-ins between so the work keeps moving."),
      ("Built for owner-run shops", "Trades, salons and wellness studios, coaches, retail and food businesses that have outgrown sticky notes and memory."),
      ("Systems you'll actually use", "Booking, follow-up, pricing and simple weekly scorecards, set up in tools you already pay for where possible."),
    ],
    "faq": [
      ("Do you meet in person in Lake County and the northwest suburbs?", "Yes. BECS is based in Wauconda, so in-person sessions across Lake County and the northwest suburbs are standard, with virtual meetings on Google Meet between them."),
      ("What kinds of businesses do you work with locally?", "Founder-led and owner-run businesses: home service and trades companies, beauty and wellness studios, coaches and consultants, creative and product brands, retail shops and food businesses."),
      ("How much does a business consultant cost?", PRICES),
      ("How do I get started?", "Book a free 45-minute discovery call or fill in the short intake form. If it's a fit, you'll get a Partnership Investment Packet with scope and investment within two business days."),
    ],
  },
  {
    "slug": "chicago",
    "name": "Chicago",
    "short": "Chicago",
    "title": "Small Business Consultant in Chicago, IL · Fractional COO",
    "desc": "Business systems, operations and fractional COO consulting for Chicago small business owners. In person in Chicago or virtual. Free 45-minute discovery call.",
    "eyebrow": "Chicago, IL",
    "h1": "Operations help for <em>Chicago</em> owners",
    "lede": "You built the business on hustle. Now the calendar, the follow-up and the money all run through you. BECS puts the systems underneath it so the business can run without you holding every piece.",
    "chips": ["In person", "Virtual", "Central Time"],
    "places": ["The Loop", "West Loop", "River North", "Lincoln Park", "Logan Square", "Pilsen", "Bronzeville", "Hyde Park", "Near suburbs"],
    "area_schema": [{"@type": "City", "name": "Chicago, Illinois"}],
    "why": [
      ("Fractional COO, not a full-time hire", "Senior operations help on a scope you can afford: process, people, pricing and the weekly rhythm that holds it together."),
      ("Offer and brand clarity", "18+ years in apparel and consumer retail behind the brand and merchandising work, alongside the systems."),
      ("Meet where you work", "In-person working sessions in Chicago by appointment, virtual the rest of the time."),
    ],
    "faq": [
      ("Do you meet clients in person in Chicago?", "Yes, by appointment. Most engagements mix in-person working sessions in Chicago with virtual meetings on Google Meet."),
      ("What is a fractional COO?", "A part-time operations leader. Instead of hiring a full-time COO, you get someone who builds your processes, scorecards and team rhythm for a set number of hours or a fixed project."),
      ("How much does a business consultant cost in Chicago?", PRICES),
      ("How do I get started?", "Book a free 45-minute discovery call or fill in the short intake form. If it's a fit, you'll get a Partnership Investment Packet with scope and investment within two business days."),
    ],
  },
  {
    "slug": "milwaukee",
    "name": "Milwaukee",
    "short": "Milwaukee",
    "title": "Small Business Consultant in Milwaukee, WI · Systems & Operations",
    "desc": "Business systems and fractional COO consulting for Milwaukee and southeast Wisconsin owners. In person by appointment or virtual. Free 45-minute discovery call.",
    "eyebrow": "Milwaukee, WI",
    "h1": "Systems for <em>Milwaukee</em> businesses",
    "lede": "BECS works with owners across Milwaukee and southeast Wisconsin who are busy, booked and still improvising the back end. We fix the back end.",
    "chips": ["In person by appointment", "Virtual", "Central Time"],
    "places": ["Milwaukee", "Wauwatosa", "West Allis", "Brookfield", "Racine", "Kenosha", "Waukesha"],
    "area_schema": [{"@type": "City", "name": "Milwaukee, Wisconsin"}, {"@type": "AdministrativeArea", "name": "Southeast Wisconsin"}],
    "why": [
      ("Close enough to show up", "Milwaukee is about an hour from the BECS home base, so in-person working sessions are on the table, with virtual meetings between."),
      ("One plan, then the build", "We start with a short diagnosis, agree the plan, then build the systems: booking, follow-up, pricing, reporting."),
      ("Handoff, not dependence", "Every engagement ends with documented systems your team can run without us."),
    ],
    "faq": [
      ("Do you work with businesses in Milwaukee and Wisconsin?", "Yes. BECS serves Milwaukee and southeast Wisconsin in person by appointment and virtually on Google Meet."),
      ("Is BECS a Wisconsin company?", "No. BECS is based in Wauconda, Illinois, about an hour south of Milwaukee, and serves Wisconsin clients from there."),
      ("How much does a business consultant cost?", PRICES),
      ("How do I get started?", "Book a free 45-minute discovery call or fill in the short intake form. If it's a fit, you'll get a Partnership Investment Packet with scope and investment within two business days."),
    ],
  },
  {
    "slug": "texas",
    "name": "Texas",
    "short": "Texas",
    "title": "Virtual Business Consultant for Texas Small Businesses",
    "desc": "Virtual business systems and fractional COO consulting for Texas owners in Houston, Dallas–Fort Worth, Austin, San Antonio and Bryan–College Station. Same Central Time zone. Free 45-minute discovery call.",
    "eyebrow": "Texas · virtual",
    "h1": "Texas owners, <em>same time zone</em>",
    "lede": "Most of Texas runs on Central Time, just like BECS. That makes virtual work easy: live working sessions in your business hours, shared plans and systems built right inside your tools.",
    "chips": ["Virtual", "Google Meet", "Central Time"],
    "places": ["Houston", "Dallas–Fort Worth", "Austin", "San Antonio", "Bryan–College Station"],
    "area_schema": [{"@type": "State", "name": "Texas"}],
    "why": [
      ("Virtual by design", "Engagements run on Google Meet and shared documents, so distance doesn't slow anything down."),
      ("Live, not async-only", "Real working sessions during Texas business hours, because Central Time is our time too."),
      ("The same P.E.S. playbook", "Plan, Evolve, Succeed: diagnose, build the systems, then hand them off documented."),
    ],
    "faq": [
      ("Do you work with businesses in Texas?", "Yes, virtually. BECS serves Texas owners over Google Meet, and because most of Texas is on Central Time, sessions happen during your normal business hours."),
      ("Do you meet in person in Texas?", "Engagements in Texas are virtual. In-person sessions are offered in the Chicago area and Milwaukee."),
      ("How much does a business consultant cost?", PRICES),
      ("How do I get started?", "Book a free 45-minute discovery call or fill in the short intake form. If it's a fit, you'll get a Partnership Investment Packet with scope and investment within two business days."),
    ],
  },
]

CSS = """
*,*::before,*::after{box-sizing:border-box}html,body{margin:0}
body{font-family:var(--font-body);color:var(--brand-navy);background:var(--brand-cream);line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:var(--brand-purple)}.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
.skip{position:absolute;left:-9999px}.skip:focus{left:16px;top:12px;background:#fff;padding:8px 12px;z-index:9}
header.top{background:var(--brand-navy);color:#fff}header.top .wrap{display:flex;align-items:center;justify-content:space-between;min-height:68px;gap:16px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:12px;text-decoration:none;color:#fff}.brand img{width:36px;height:36px;border-radius:6px;background:#fff}
.brand span{font-weight:600;letter-spacing:.06em;font-size:.875rem;text-transform:uppercase}
.top nav{display:flex;gap:18px}.top nav a{color:#fff;font-family:var(--font-mono-label);font-size:.75rem;letter-spacing:.14em;text-transform:uppercase;text-decoration:none;opacity:.85}
.top nav a:hover{opacity:1;color:var(--brand-lime)}
.crumbs{font-size:.8rem;margin:0 0 14px;opacity:.85}.crumbs a{color:#fff}
.hero{background:linear-gradient(160deg,var(--brand-navy) 0%,var(--brand-purple) 100%);color:#fff;padding:48px 0 88px}
.eyebrow{font-family:var(--font-mono-label);font-size:.8125rem;letter-spacing:.2em;text-transform:uppercase;color:var(--brand-lime);margin:0 0 14px}
h1{font-family:var(--font-display);font-weight:400;font-size:clamp(2.75rem,7vw,5rem);line-height:.95;text-transform:uppercase;margin:0 0 18px}h1 em{font-style:normal;color:var(--brand-lime)}
.lede{font-size:1.125rem;max-width:660px;opacity:.92;margin:0 0 24px}
.chips{display:flex;flex-wrap:wrap;gap:10px;padding:0;margin:0 0 28px;list-style:none}
.chips li{font-family:var(--font-mono-label);font-size:.75rem;letter-spacing:.1em;text-transform:uppercase;border:1px solid rgba(255,255,255,.35);border-radius:999px;padding:7px 14px}
.btn{display:inline-block;background:var(--brand-lime);color:var(--brand-navy);font-weight:600;text-decoration:none;padding:13px 22px;border-radius:10px;margin:0 8px 8px 0}
.btn.ghost{background:transparent;border:1.5px solid currentColor;color:inherit}
main .wrap{margin-top:-48px;padding-bottom:56px;display:grid;gap:24px}
.card{background:#fff;border:1px solid var(--border);border-radius:14px;padding:28px;box-shadow:0 10px 30px rgba(45,42,95,.08)}
h2{font-family:var(--font-display);font-weight:400;text-transform:uppercase;font-size:1.9rem;line-height:1.1;margin:0 0 16px;color:var(--brand-purple)}
h3{font-size:1.05rem;margin:0 0 6px;color:var(--brand-navy)}
.grid3{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:20px}.grid3 p{margin:0}
.places{display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:0;list-style:none}.places li{background:var(--brand-cream);border-radius:8px;padding:6px 12px;font-size:.9rem}
.pes{display:flex;gap:8px;flex-wrap:wrap}.pes span{font-family:var(--font-display);font-size:1.1rem;background:var(--brand-cream);color:var(--brand-purple);border-radius:8px;padding:6px 12px}
details{border-top:1px solid var(--border);padding:14px 0}details:first-of-type{border-top:0}
summary{cursor:pointer;font-weight:600}details p{margin:10px 0 0}
.cta{background:var(--brand-navy);color:#fff}.cta h2{color:var(--brand-lime)}
.others{display:flex;flex-wrap:wrap;gap:10px;padding:0;margin:0;list-style:none}
.area-list{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));gap:20px;padding:0;margin:0;list-style:none}
.area-list a{display:block;text-decoration:none;color:inherit;height:100%}.area-list p{margin:6px 0 0}
footer{background:var(--brand-navy);color:rgba(255,255,255,.85);font-size:.875rem;padding:28px 0}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}footer a{color:var(--brand-lime);text-decoration:none}
:focus-visible{outline:3px solid var(--brand-lime);outline-offset:2px}
"""

e = html.escape

def head(title, desc, path, schema):
    url = SITE + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} · The B.E. Consulting Solutions</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:site_name" content="The B.E. Consulting Solutions">
<meta property="og:image" content="{SITE}/assets/og-image.png">
<meta property="og:image:alt" content="The B.E. Consulting Solutions logo with the tagline Plan. Evolve. Succeed.">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2B287E">
<link rel="icon" type="image/png" href="/assets/logos/becs-monogram.png">
<link rel="stylesheet" href="{DS}/tokens/colors.css">
<link rel="stylesheet" href="{DS}/tokens/typography.css">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
  <a class="brand" href="/"><img src="/assets/logos/becs-monogram.png" alt="" width="36" height="36"><span>The B.E. Consulting Solutions</span></a>
  <nav aria-label="Main"><a href="/services">Services</a><a href="/areas/">Areas</a><a href="/book">Book a call</a></nav>
</div></header>
"""

FOOT = f"""<footer><div class="wrap">
  <span>The B.E. Consulting Solutions · Wauconda, IL · <a href="tel:{PHONE_TEL}">{PHONE}</a> · <a href="mailto:beconsultingsolutions@gmail.com">beconsultingsolutions@gmail.com</a></span>
  <span><a href="/areas/">All service areas</a> · <a href="/">Home</a></span>
</div></footer>
</body>
</html>
"""

def crumbs_schema(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + p} for i, (n, p) in enumerate(items)]}

def area_page(a):
    path = f"/areas/{a['slug']}/"
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": SITE + path + "#page", "url": SITE + path, "name": a["title"],
         "description": a["desc"], "dateModified": TODAY, "isPartOf": {"@id": SITE + "/#website"},
         "about": {"@id": SITE + path + "#service"}},
        {"@type": "Service", "@id": SITE + path + "#service", "name": f"Business systems and fractional COO consulting in {a['name']}",
         "serviceType": "Business consulting", "provider": {"@id": BIZ}, "areaServed": a["area_schema"],
         "offers": {"@type": "Offer", "price": "497", "priceCurrency": "USD", "name": "P.E.S. Reality Check"}},
        {"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": ans}} for q, ans in a["faq"]]},
        crumbs_schema([("Home", "/"), ("Service areas", "/areas/"), (a["short"], path)]),
    ]}
    src = "area-" + a["slug"]
    why = "".join(f"<div><h3>{e(t)}</h3><p>{e(d)}</p></div>" for t, d in a["why"])
    places = "".join(f"<li>{e(p)}</li>" for p in a["places"])
    faq = "".join(f"<details><summary>{e(q)}</summary><p>{e(ans)}</p></details>" for q, ans in a["faq"])
    others = "".join(f'<li><a class="btn ghost" href="/areas/{o["slug"]}/">{e(o["short"])}</a></li>' for o in AREAS if o is not a)
    chips = "".join(f"<li>{e(c)}</li>" for c in a["chips"])
    body = f"""
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › <a href="/areas/">Service areas</a> › {e(a['short'])}</nav>
  <p class="eyebrow">{e(a['eyebrow'])}</p>
  <h1>{a['h1']}</h1>
  <p class="lede">{e(a['lede'])}</p>
  <ul class="chips">{chips}</ul>
  <a class="btn" href="/book">Book a free discovery call</a><a class="btn ghost" href="/intake?src={src}">Start the intake</a>
</div></section>
<main id="main"><div class="wrap">
  <section class="card" aria-labelledby="how"><h2 id="how">How BECS helps in {e(a['short'])}</h2><div class="grid3">{why}</div></section>
  <section class="card" aria-labelledby="where"><h2 id="where">Where we work</h2>
    <p>Owners in and around these communities work with BECS, along with clients across the US.</p>
    <ul class="places">{places}</ul></section>
  <section class="card" aria-labelledby="pes"><h2 id="pes">The P.E.S. framework</h2>
    <p><strong>Plan.</strong> Diagnose what's really costing you time and money. <strong>Evolve.</strong> Build the systems: offer, booking, follow-up, pricing, reporting. <strong>Succeed.</strong> Hand them off, documented, so your team runs them without you.</p>
    <div class="pes" aria-hidden="true"><span>Plan.</span><span>Evolve.</span><span>Succeed.</span></div></section>
  <section class="card" aria-labelledby="faq"><h2 id="faq">Questions owners ask</h2>{faq}</section>
  <section class="card cta" aria-labelledby="next"><h2 id="next">Start with a free 45-minute call</h2>
    <p>Bring your biggest headache. Leave with a straight answer on what to fix first.</p>
    <a class="btn" href="/book">Book a discovery call</a><a class="btn ghost" href="tel:{PHONE_TEL}">Call {PHONE}</a></section>
  <section class="card" aria-labelledby="more"><h2 id="more">Other service areas</h2><ul class="others">{others}</ul></section>
</div></main>
"""
    out = ROOT / "areas" / a["slug"] / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(encoding="utf-8", data=head(a["title"], a["desc"], path, schema) + body + FOOT)

def hub():
    path = "/areas/"
    title = "Service Areas · Chicago, Lake County, Milwaukee & Texas"
    desc = "Where The B.E. Consulting Solutions works: in person across Chicago, Lake County and the northwest suburbs, and Milwaukee; virtually across Texas and the US."
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": SITE + path + "#page", "url": SITE + path, "name": title, "description": desc,
         "dateModified": TODAY, "isPartOf": {"@id": SITE + "/#website"},
         "hasPart": [{"@id": f"{SITE}/areas/{a['slug']}/#page"} for a in AREAS]},
        crumbs_schema([("Home", "/"), ("Service areas", path)]),
    ]}
    cards = "".join(f'<li class="card"><a href="/areas/{a["slug"]}/"><h2>{e(a["short"])}</h2><p>{e(a["desc"])}</p></a></li>' for a in AREAS)
    body = f"""
<section class="hero"><div class="wrap">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> › Service areas</nav>
  <p class="eyebrow">Service areas</p>
  <h1>Where <em>BECS</em> works</h1>
  <p class="lede">Based in Wauconda, Illinois. In person across Lake County, the northwest suburbs, Chicago and Milwaukee. Virtual everywhere else in the US, including Texas.</p>
  <a class="btn" href="/book">Book a free discovery call</a>
</div></section>
<main id="main"><div class="wrap"><ul class="area-list">{cards}</ul></div></main>
"""
    (ROOT / "areas").mkdir(exist_ok=True)
    (ROOT / "areas" / "index.html").write_text(encoding="utf-8", data=head(title, desc, path, schema) + body + FOOT)

for a in AREAS:
    area_page(a)
hub()
print("built", len(AREAS) + 1, "pages")
