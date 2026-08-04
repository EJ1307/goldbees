#!/usr/bin/env python3
"""Generate static blog pages + index from Goldbees_30_Blog_Articles.md.

Each article becomes its own indexable HTML page under blog/.
Listing pages (journal.html, index.html) read blog-index.js and reveal
one article per day via client-side date gating. Re-runnable.
"""
import re, math, html, datetime, pathlib

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "Goldbees_30_Blog_Articles.md"
OUT = ROOT / "blog"
BASE_DATE = datetime.date(2026, 8, 2)          # day the first article goes live
IMAGES = ["botanical-soaps.png", "botanicals.png", "home-ritual.png"]
SITE = "https://goldbees.example"              # <-- change to real domain for canonical/sitemap

# --- parse -----------------------------------------------------------------
text = SRC.read_text(encoding="utf-8")
# split on "## Blog N — Title" headings (ignores the trailing "## Sources" block)
parts = re.split(r"(?m)^##\s+Blog\s+(\d+)\s*[—-]\s*(.+?)\s*$", text)
# parts = [preamble, num, title, body, num, title, body, ...]
articles = []
for i in range(1, len(parts), 3):
    num = int(parts[i])
    title = parts[i + 1].strip()
    body_raw = parts[i + 2]
    # stop body at the article separator
    body_raw = body_raw.split("\n---", 1)[0]
    lines = [l.strip() for l in body_raw.strip().split("\n")]
    meta = ""
    paras = []
    for l in lines:
        if not l:
            continue
        if l.lower().startswith("meta description:"):
            meta = l.split(":", 1)[1].strip()
        else:
            paras.append(l)
    articles.append({"num": num, "title": title, "meta": meta, "paras": paras})

articles.sort(key=lambda a: a["num"])


def slugify(t, cap=70):
    s = re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")
    if len(s) > cap:                      # trim at a word boundary
        s = s[:cap].rsplit("-", 1)[0]
    return s


def categorize(t):
    s = t.lower()
    if any(k in s for k in ("spice", "chilli", "cumin", "turmeric")):
        return "SPICES"
    if any(k in s for k in ("oil", "palm", "soybean", "sunflower", "edible")):
        return "EDIBLE OIL"
    if any(k in s for k in ("duty", "tariff", "gst", "igst", "drawback",
                            "anti-dumping", "hs code", "bill of entry", "customs")):
        return "DUTY & CUSTOMS"
    if any(k in s for k in ("futures", "hedg", "option", "elasticity", "marginal",
                            "demand", "supply", "cobweb", "substitut", "rupee",
                            "deficit", "commodit")):
        return "MARKETS"
    return "TRADE BASICS"


def esc_attr(s):
    return html.escape(s, quote=True)


def esc_text(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# --- build per-article records --------------------------------------------
for idx, a in enumerate(articles):
    a["slug"] = slugify(a["title"])
    a["category"] = categorize(a["title"])
    a["date"] = (BASE_DATE + datetime.timedelta(days=idx)).isoformat()
    a["image"] = IMAGES[idx % len(IMAGES)]
    words = sum(len(p.split()) for p in a["paras"])
    a["read"] = max(3, math.ceil(words / 200))

# guard against duplicate slugs
seen = {}
for a in articles:
    if a["slug"] in seen:
        a["slug"] = f'{a["slug"]}-{a["num"]}'
    seen[a["slug"]] = True

MONTHS = ["", "January", "February", "March", "April", "May", "June", "July",
          "August", "September", "October", "November", "December"]


def human_date(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{d.day} {MONTHS[d.month]} {d.year}"


HEADER = """<div class="top"><div class="wrap">GOLDBEES TRADE JOURNAL · INDIA → THE WORLD</div></div>
<header><div class="wrap"><div class="brandrow"><p class="brand-note">Curating India’s everyday rituals for the world.</p><a class="logo" href="../index.html"><img src="../golbees_logo.png" alt="Goldbees Global Exports"></a><p class="brand-note right">Responsible sourcing.<br>Delivered with trust.</p></div><nav><a class="menu" href="#">☰</a><a href="../about.html">About</a><a href="../collections.html">What we do</a><a href="../why.html">Why Goldbees</a><a href="../journal.html">Trade Journal</a><a href="../contact.html">Contact</a><a class="enquire" href="../contact.html">Buyer enquiry</a></nav></div></header>"""

FOOTER = """<footer><div class="wrap" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:8px"><span><strong>GOLDBEES</strong> — Exports &amp; Imports</span><span style="display:flex;gap:20px"><a href="../about.html">About</a><a href="../collections.html">What we do</a><a href="../contact.html">Contact</a></span><span>© 2026 Goldbees</span></div></footer>"""

BADGE_CSS = """.nb{display:inline-block;background:var(--rose);color:#fff;font:600 9px 'DM Mono',monospace;letter-spacing:.12em;padding:3px 7px;margin-left:10px;border-radius:2px;vertical-align:middle;text-transform:uppercase}"""

PAGE = """<!doctype html><html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title_attr} | Goldbees Trade Journal</title>
<meta name="description" content="{meta_attr}">
<link rel="canonical" href="{site}/blog/{slug}.html">
<meta property="og:type" content="article">
<meta property="og:title" content="{title_attr}">
<meta property="og:description" content="{meta_attr}">
<meta property="og:image" content="{site}/{image}">
<link rel="stylesheet" href="../article.css">
<style>{badge_css}</style>
</head><body>
{header}
<main class="wrap">
<header class="article-head"><p class="eyebrow">{category}<span class="nb" id="nb" hidden>New Blog</span></p><h1>{title_text}</h1><p class="dek">{meta_text}</p><p class="meta">GOLDBEES TRADE JOURNAL · {human} · {read} MIN READ</p></header>
<img class="hero" src="../{image}" alt="{title_attr}" loading="lazy">
<article class="copy">{body}</article>
<nav class="next"><a href="../journal.html">← All briefings</a><a href="../contact.html">Start an enquiry ↗</a></nav>
</main>
{footer}
<script src="../blog-index.js"></script>
<script>
(function(){{var t=new Date();t.setHours(0,0,0,0);
var pub=BLOG.filter(function(b){{return new Date(b.date+"T00:00:00")<=t;}}).sort(function(a,b){{return new Date(b.date+"T00:00:00")-new Date(a.date+"T00:00:00");}});
if(pub[0]&&pub[0].slug==="{slug}"){{document.getElementById("nb").hidden=false;}}}})();
</script>
</body></html>"""

# --- write pages -----------------------------------------------------------
OUT.mkdir(exist_ok=True)
# clear old generated pages
for old in OUT.glob("*.html"):
    old.unlink()

for a in articles:
    body = "".join(f"<p>{esc_text(p)}</p>" for p in a["paras"])
    page = PAGE.format(
        title_attr=esc_attr(a["title"]),
        title_text=esc_text(a["title"]),
        meta_attr=esc_attr(a["meta"]),
        meta_text=esc_text(a["meta"]),
        category=a["category"],
        slug=a["slug"],
        image=a["image"],
        human=human_date(a["date"]),
        read=a["read"],
        body=body,
        header=HEADER,
        footer=FOOTER,
        badge_css=BADGE_CSS,
        site=SITE,
    )
    (OUT / f'{a["slug"]}.html').write_text(page, encoding="utf-8")

# --- write blog-index.js ---------------------------------------------------
def js_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

rows = []
for a in articles:
    rows.append(
        "{slug:%s,title:%s,dek:%s,category:%s,date:%s,image:%s,read:%d}" % (
            js_str(a["slug"]), js_str(a["title"]), js_str(a["meta"]),
            js_str(a["category"]), js_str(a["date"]), js_str(a["image"]), a["read"])
    )
index_js = "const BLOG=[\n" + ",\n".join(rows) + "\n];"
(ROOT / "blog-index.js").write_text(index_js, encoding="utf-8")

# --- write sitemap.xml -----------------------------------------------------
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemap.org/schemas/sitemap/0.9">']
for page in ["index.html", "journal.html", "about.html", "collections.html",
             "why.html", "contact.html"]:
    sm.append(f"  <url><loc>{SITE}/{page}</loc></url>")
for a in articles:
    sm.append(f'  <url><loc>{SITE}/blog/{a["slug"]}.html</loc><lastmod>{a["date"]}</lastmod></url>')
sm.append("</urlset>")
(ROOT / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")

print(f"Generated {len(articles)} blog pages -> {OUT}")
for a in articles:
    print(f'  {a["date"]}  [{a["category"]:<14}] {a["slug"]}.html')
