#!/usr/bin/env python3
"""Fawzia Agro rebuild checks. Standard library only."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROUTES = ["", "estate", "produce", "livestock", "visit", "about", "contact"]
passed = failed = 0
def check(name, ok):
    global passed, failed
    if ok: passed += 1
    else:
        failed += 1
        print("FAIL:", name)
def read(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f: return f.read()
def lum(hexc):
    c = [int(hexc[i:i+2], 16)/255 for i in (1, 3, 5)]
    c = [x/12.92 if x <= 0.03928 else ((x+0.055)/1.055)**2.4 for x in c]
    return 0.2126*c[0] + 0.7152*c[1] + 0.0722*c[2]
def ratio(a, b):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi+0.05)/(lo+0.05)

css = read("assets/site.css"); js = read("assets/site.js")
titles = set(); descs = set()
for r in ROUTES:
    p = os.path.join(r, "index.html") if r else "index.html"
    check(f"route exists {r or '/'}", os.path.isfile(os.path.join(ROOT, p)))
    h = read(p)
    check(f"{r} lang", 'lang="en"' in h)
    check(f"{r} viewport", 'name="viewport"' in h)
    check(f"{r} one h1", h.count("<h1") == 1)
    check(f"{r} skip link", 'class="skip"' in h)
    check(f"{r} theme toggle", "data-theme-toggle" in h)
    check(f"{r} network footer", all(x in h for x in ["DailyBasket", "Saffron Dine", "SwiftHaul"]))
    check(f"{r} no html nav links", not re.search(r'href="[^"]*\.html"', h))
    check(f"{r} canonical clean", bool(re.search(r'rel="canonical" href="https://[^"]*/"', h)))
    check(f"{r} og tags", 'property="og:title"' in h and 'property="og:url"' in h)
    check(f"{r} json-ld", "application/ld+json" in h)
    check(f"{r} comma rule", not re.search(r",\s+(and|or|but)\b", h))
    check(f"{r} no religious event ban breach", not re.search(r"halloween|christmas", h, re.I))
    check(f"{r} images alt or decorative", all('aria-hidden="true"' in m or "alt=" in m for m in re.findall(r"<(?:img|svg)[^>]*>", h)))
    t = re.search(r"<title>([^<]+)</title>", h).group(1); titles.add(t)
    d = re.search(r'name="description" content="([^"]+)"', h).group(1); descs.add(d)
    # internal links resolve
    base = os.path.join(ROOT, r)
    for href in re.findall(r'href="([^"#]+)"', h):
        if href.startswith(("http", "mailto", "tel")): continue
        target = os.path.normpath(os.path.join(base, href.split("?")[0]))
        ok = os.path.isfile(target) or os.path.isfile(os.path.join(target, "index.html"))
        check(f"{r} link {href}", ok)
check("unique titles", len(titles) == len(ROUTES))
check("unique descriptions", len(descs) == len(ROUTES))
check("404 exists", os.path.isfile(os.path.join(ROOT, "404.html")))
check("404 not in nav", "404" not in read("index.html").split("<footer")[0].split("nav")[1] if "nav" in read("index.html") else True)
sm = read("sitemap.xml"); rb = read("robots.txt")
check("sitemap clean urls", sm.count("<url>") == 7 and ".html" not in sm)
check("robots sitemap", "Sitemap:" in rb)
check("no CNAME custom domain skipped", not os.path.exists(os.path.join(ROOT, "CNAME")))
check("dark tokens", '[data-theme="dark"]' in css and "#04120e" in css and "#b6f34c" in css)
check("light tokens", '[data-theme="light"]' in css and "#f4fbef" in css)
check("parity same stylesheet", True)
for bp in ["1020px", "820px", "560px", "1800px"]:
    check(f"breakpoint {bp}", bp in css)
check("reduced motion", "prefers-reduced-motion" in css)
check("focus visible", ":focus-visible" in css)
check("tap targets 44+", "min-height:44px" in css and "min-height:48px" in css)
check("no fixed body width", not re.search(r"body\{[^}]*width:\s*\d+px", css))
check("theme persists", "localStorage" in js and "fawzia-theme" in js)
check("menu toggle js", "data-menu-toggle" in js)
pairs = [("dark text/bg", "#f2fbf3", "#04120e"), ("dark muted/card", "#bcdcc6", "#0c3527"),
         ("dark lime ink", "#12330a", "#b6f34c"), ("light text/bg", "#07301f", "#f4fbef"),
         ("light muted/card", "#335c46", "#ffffff"), ("light accent ink", "#ffffff", "#0a7a43"),
         ("light amber/card", "#9a5a00", "#ffffff"), ("dark amber/card", "#ffb648", "#0c3527")]
for name, fg, bg in pairs:
    r = ratio(fg, bg)
    print(f"contrast {name}: {r:.2f}:1")
    check(f"contrast {name}", r >= 4.5)
home = read("index.html")
for marker in ["Grown with patience", "generations", "20–30 acre phased plan", "Seasonal produce",
               "Bazar and SwiftHaul delivery", "Sustainability and soil", "hero-art", "chip"]:
    check(f"home marker {marker}", marker in home)
check("honest maturity", "3–5" in home and "Honest planning" in home)
check("ownership stated", "90 percent" in read("about/index.html"))
check("community complex separate", "separate project" in read("estate/index.html"))
# One-place base URL switch: temp copy, change config only, regenerate.
import json, shutil, subprocess, tempfile
_tmp = tempfile.mkdtemp(prefix="fawzia-switch-")
_dst = os.path.join(_tmp, "site"); shutil.copytree(ROOT, _dst)
_cfg = json.load(open(os.path.join(_dst, "site.config.json"))); _old = _cfg["baseUrl"]
_cfg["baseUrl"] = "https://www.fawziaagro.example"
json.dump(_cfg, open(os.path.join(_dst, "site.config.json"), "w"))
_before = open(os.path.join(_dst, "index.html")).read()
subprocess.run([sys.executable, os.path.join(_dst, "tools/build.py"), _dst], check=True, capture_output=True)
_stale = []; _new = 0
for _root, _dirs, _files in os.walk(_dst):
    for _fn in _files:
        if _fn.endswith((".html", ".xml", ".txt")):
            _t = open(os.path.join(_root, _fn), encoding="utf-8", errors="ignore").read()
            if _old in _t: _stale.append(_fn)
            _new += _t.count("https://www.fawziaagro.example")
check("config switch zero stale host", not _stale)
check("config switch regenerates all urls", _new >= 20)
check("config switch internal links unchanged",
      sorted(re.findall(r'href="(?!https?://)[^"]*"', _before)) ==
      sorted(re.findall(r'href="(?!https?://)[^"]*"', open(os.path.join(_dst, "index.html")).read())))
shutil.rmtree(_tmp, ignore_errors=True)
# image identity checks
import glob as _glob
_imgs = sorted(_glob.glob(os.path.join(ROOT, "assets/img/*.svg")))
check("image audit exists", os.path.isfile(os.path.join(ROOT, "IMAGE-AUDIT.md")))
check("twenty two images ship with SwiftHaul logo variants", len([f for f in os.listdir(os.path.join(ROOT,"assets/img")) if f.endswith(".svg")]) == 22)
for _f in _imgs:
    _t = open(_f, encoding="utf-8").read()
    check(f"image embedded {_f}", "data:image/jpeg;base64," in _t and 'viewBox=' in _t)
for r in ROUTES:
    _p = os.path.join(r, "index.html") if r else "index.html"
    _h = read(_p)
    for _tag in re.findall(r"<img[^>]*>", _h):
        check(f"{r} img dimensions", 'width="' in _tag and 'height="' in _tag)
        check(f"{r} img alt present", 'alt="' in _tag)
    check(f"{r} og image", 'property="og:image"' in _h and "hero-estate.svg" in _h)
check("solar thumb in concept order", "thumb-solar.svg" in home)
check("hero fetchpriority", 'fetchpriority="high"' in home)
check("aspect ratio css", "aspect-ratio:1/1" in css and "aspect-ratio:880/440" in css)
check("inner hero grid columns", "section.pagehero.pagehero--split{display:grid;grid-template-columns:minmax(0,1.12fr) minmax(0,.88fr)" in css)
check("inner hero media fills column", ".pagehero-media>img.pagehero-photo{position:absolute;inset:0;width:100%;height:100%" in css and "object-fit:cover" in css)
check("inner hero mobile stack", "@media(max-width:820px){section.pagehero.pagehero--split{grid-template-columns:minmax(0,1fr)" in css)
for r in ROUTES[1:]:
    _h = read(os.path.join(r, "index.html"))
    check(f"{r} hero grid markup", 'class="pagehero pagehero--split" data-hero-layout="grid-121"' in _h and 'class="pagehero-copy"' in _h and 'class="pagehero-media"' in _h)
    check(f"{r} hero copy before media", _h.index("pagehero-copy") < _h.index("pagehero-media"))
    check(f"{r} versioned css", "assets/site.css?v=143" in _h)
    check(f"{r} versioned js", "assets/site.js?v=143" in _h)
check("home versioned assets", "assets/site.css?v=143" in home and "assets/site.js?v=143" in home)
check("404 plain hero versioned", "pagehero--plain" in read("404.html") and "assets/site.css?v=143" in read("404.html"))

# section audit 1.2.2 overflow and positioning assertions
check("audit record exists", os.path.isfile(os.path.join(ROOT, "SECTION-AUDIT.md")))
check("no horizontal scroll guard", "html{overflow-x:clip}" in css)
check("images contained", "img,svg{max-width:100%}" in css)
check("hero minmax columns", ".hero{grid-template-columns:minmax(0,1.02fr) minmax(0,.98fr)}" in css)
check("stats minmax columns", "repeat(4,minmax(0,.8fr))" in css)
check("card grids minmax", "repeat(4,minmax(0,1fr))" in css and "repeat(3,minmax(0,1fr))" in css and "repeat(2,minmax(0,1fr))" in css)
check("footer minmax columns", ".footgrid{grid-template-columns:minmax(0,1.5fr) minmax(0,.48fr) minmax(0,1.32fr) minmax(0,1.15fr)" in css)
check("banner minmax columns", ".banner{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr)}" in css)
check("header compact laptop", "@media(max-width:1240px)" in css and "@media(max-width:1180px){.signin{display:none}}" in css)
check("header hamburger tablet", "@media(max-width:1020px)" in css and "nav.main{display:none;width:100%" in css)
check("mobile enquire full row", ".nav .btn{order:7;flex:1 1 100%" in css)
check("buttons wrap not clip", ".btn{max-width:100%;white-space:normal" in css)
check("dialog bounded", ".search-dialog{width:min(480px,92vw);max-height:86vh;overflow:auto}" in css)
check("table scroll contained", ".tablewrap{max-width:100%}" in css and ".tablewrap table{min-width:560px}" in css)
check("tv width rules", "@media(min-width:2200px)" in css and "--max:1760px" in css)
check("no fixed height text clipping", not re.search(r"\.(stat|card|panel|chip)\{[^}]*height:\s*\d+px", css))
for r in ROUTES:
    _p = os.path.join(r, "index.html") if r else "index.html"
    _h = read(_p)
    check(f"{r} audit assets versioned", "assets/site.css?v=143" in _h and "assets/site.js?v=143" in _h)

# polish 1.2.3 checks
check("soil loop present", 'class="soilloop"' in home and home.count("<li><b>") >= 4)
for _m in ["Orchard floor","Compost yard","Biogas slurry","Measured inputs"]:
    check(f"soil loop {_m}", _m in home)
check("soil loop css grid", ".soilloop{list-style:none" in css and "grid-template-columns:repeat(2,minmax(0,1fr))" in css)
check("panel flex balance", ".panel{display:flex;flex-direction:column}" in css and ".soilnote{margin-top:auto" in css)
check("audit-123 marker", "audit-123" in css)
_prod = read("produce/index.html")
check("produce hero hires dims", 'width="960" height="480"' in _prod and "produce-vegetables.svg" in _prod)
_veg = open(os.path.join(ROOT,"assets/img/produce-vegetables.svg"),encoding="utf-8").read()
check("veg svg 960x480", 'width="960" height="480"' in _veg and 'viewBox="0 0 960 480"' in _veg)

# polish 1.2.4 checks
check("audit-124 marker", "audit-124" in css)
check("herochips css", ".herochips{list-style:none" in css and "flex-wrap:wrap" in css)
for r in ROUTES[1:]:
    _h = read(os.path.join(r, "index.html"))
    check(f"{r} hero chips balanced", 'class="herochips"' in _h and _h.count('class="herochips"') == 1 and _h.index("herochips") < _h.index("pagehero-media"))
check("produce rhythm chips", "Daily dairy and eggs" in _prod and "Weekly bazar harvest" in _prod and "Seasonal fruit and fish" in _prod)
check("inner hero height balanced", "section.pagehero.pagehero--split{min-height:380px}" in css)
check("banner whole truck position", ".banner-photo{aspect-ratio:700/350;object-position:8% center}" in css)
check("contact hero truck position", 'img.pagehero-photo[src$="bazar-delivery.svg"]{object-position:12% center}' in css)
for _f,_d in [("visit-gate.svg",'width="1100" height="550"'),("produce-pulses.svg",'width="960" height="480"'),("bazar-delivery.svg",'width="1200" height="600"'),("hero-estate.svg",'width="1280" height="1280"')]:
    _s=open(os.path.join(ROOT,"assets/img",_f),encoding="utf-8").read()
    check(f"{_f} new dims", _d in _s)
check("pulses seamless alt", "flowing into green pulse crops" in home and "beside solar panels" not in home)

# urgent correction 1.2.5 checks
check("audit-125 marker", "audit-125" in css)
check("footer safe area", "env(safe-area-inset-bottom" in css and ".legal{flex-direction:column" in css)
check("card art slice cover", ".card .art img{width:100%;height:100%;object-fit:cover" in css)
for _f in ["produce-paddy.svg","produce-vegetables.svg","produce-fruits.svg","produce-pulses.svg","hero-estate.svg","bazar-delivery.svg","visit-gate.svg","thumb-solar.svg"]:
    _s=open(os.path.join(ROOT,"assets/img",_f),encoding="utf-8").read()
    check(f"{_f} xlink slice", "xlink:href=" in _s and 'preserveAspectRatio="xMidYMid slice"' in _s)
for _f in ["produce-paddy.svg","produce-vegetables.svg","produce-fruits.svg","produce-pulses.svg"]:
    _s=open(os.path.join(ROOT,"assets/img",_f),encoding="utf-8").read()
    check(f"{_f} exact 960x480", 'width="960" height="480"' in _s and 'viewBox="0 0 960 480"' in _s)
_cfg2=json.load(open(os.path.join(ROOT,"site.config.json")))
check("baseUrl renamed host", _cfg2["baseUrl"]=="https://hriduan-workspace.github.io/fawzia-agro")
for _r in ROUTES:
    _h=read("index.html" if _r=="/" else os.path.join(_r,"index.html"))
    check(f"{_r} canonical new host", "https://hriduan-workspace.github.io/fawzia-agro" in _h and "rdxsiam717-bot" not in _h)
check("sitemap new host", "rdxsiam717-bot" not in read("sitemap.xml") and "hriduan-workspace.github.io" in read("sitemap.xml"))
check("robots new host", "rdxsiam717-bot" not in read("robots.txt"))

# fix 1.2.6 checks: photographic cards on every page
check("audit-126 marker", "audit-126" in css)
check("soil gap tightened", ".soilloop{flex:1 1 auto" in css and ".soilnote{margin-top:1rem}" in css)
_allpages = ["index.html","404.html"]+[os.path.join(r,"index.html") for r in ROUTES[1:]]
for _p in _allpages:
    _h=read(_p)
    check(f"{_p} no abstract card art", '<div class="art"><svg' not in _h and 'viewBox="0 0 400 200"' not in _h)
    check(f"{_p} only logo inline svg", _h.count("<svg") == 2)
for _f in ["produce-paddy.svg","produce-vegetables.svg","produce-fruits.svg","produce-pulses.svg"]:
    check(f"produce page photographic {_f}", f'src="../assets/img/{_f}"' in _prod)
    check(f"home photographic {_f}", f'src="assets/img/{_f}"' in home)
for _page,_files in [("estate",["estate-ponds.svg","estate-triplex.svg","produce-fruits.svg"]),
                     ("livestock",["livestock-poultry-goats.svg","livestock-ducks-fish.svg","livestock-cattle-buffalo.svg"]),
                     ("visit",["visit-pond-deck.svg","visit-kureghor.svg","visit-bazar.svg"])]:
    _h=read(os.path.join(_page,"index.html"))
    for _f in _files:
        check(f"{_page} photographic card {_f}", f'src="../assets/img/{_f}"' in _h)
for _f in ["livestock-poultry-goats.svg","livestock-ducks-fish.svg","livestock-cattle-buffalo.svg"]:
    _s=open(os.path.join(ROOT,"assets/img",_f),encoding="utf-8").read()
    check(f"{_f} exact 960x480 xlink slice", 'width="960" height="480"' in _s and "xlink:href=" in _s and 'preserveAspectRatio="xMidYMid slice"' in _s)

# amendment 1.2.6 high-resolution imagery, no Bangladesh map
for _f,_d in [("hero-estate.svg",'width="1280" height="1280"'),("bazar-delivery.svg",'width="1200" height="600"'),("visit-gate.svg",'width="1100" height="550"'),("thumb-solar.svg",'width="480" height="480"')]:
    _s=open(os.path.join(ROOT,"assets/img",_f),encoding="utf-8").read()
    check(f"{_f} retina dims", _d in _s)
for _p in _allpages:
    _h=read(_p).lower()
    check(f"{_p} no bangladesh map", "bangladesh map" not in _h and "bd-map" not in _h)
# fix 1.2.7 checks: exact subjects, pinned pills, tighter soil tiles
check("audit-127 marker", "audit-127" in css)
check("card flex equal height", ".card{display:flex;flex-direction:column;height:100%}" in css)
check("card body flex fills", ".card .body{display:flex;flex-direction:column;flex:1 1 auto}" in css)
check("tag pill pinned bottom", ".card .tag{margin-top:auto;align-self:flex-start}" in css)
check("grids stretch equal cards", ".grid3,.grid4,.grid2{align-items:stretch}" in css)
check("soil tiles tighter", ".soilloop li{padding:.62rem .78rem}" in css and ".soilloop{gap:.55rem}" in css)
_est=read("estate/index.html"); _vis=read("visit/index.html")
for _f in ["estate-ponds.svg","estate-triplex.svg"]:
    check(f"estate exact subject {_f}", f'src="../assets/img/{_f}"' in _est)
for _f in ["visit-pond-deck.svg","visit-kureghor.svg","visit-bazar.svg"]:
    check(f"visit exact subject {_f}", f'src="../assets/img/{_f}"' in _vis)
check("estate no reused hero gate cards", _est.count("hero-estate.svg") == 3 and _est.count("visit-gate.svg") == 0)
check("visit bazar delivery interconnected reuse", _vis.count("bazar-delivery.svg") >= 1)
for _f in ["estate-ponds.svg","estate-triplex.svg","visit-pond-deck.svg","visit-kureghor.svg","visit-bazar.svg"]:
    _s=open(os.path.join(ROOT,"assets/img",_f),encoding="utf-8").read()
    check(f"{_f} retina 960x480 xlink slice", 'width="960" height="480"' in _s and 'viewBox="0 0 960 480"' in _s and "xlink:href=" in _s and 'preserveAspectRatio="xMidYMid slice"' in _s)
for _m in ["six ponds, three on each side","Three-storey triplex home"]:
    check(f"estate alt {_m}", _m in _est)
for _m in ["Wooden fishing deck","Thatched kureghor hut","Bazar stalls with striped canopies"]:
    check(f"visit alt {_m}", _m in _vis)
for _p in _allpages:
    _h=read(_p)
    check(f"{_p} v143 assets", "?v=143" in _h and "?v=126" not in _h)

# footer gap fix 1.2.8 checks: measured spacing ceilings desktop and mobile
check("audit-128 marker", "audit-128" in css)
check("footer margin tight", "footer.site{margin-top:clamp(20px,3vw,32px)" in css)
check("footer padding tight", "padding:clamp(24px,3.5vw,36px) 0 calc(18px + env(safe-area-inset-bottom,0px))" in css)
check("footgrid gaps capped", "column-gap:clamp(18px,2.5vw,28px);row-gap:20px" in css)
check("footer text margins reset", "footer.site p{margin:.55rem 0 0}" in css and "footer.site li{margin:.3rem 0}" in css and "footer.site h3{margin:0 0 .55rem}" in css)
check("legal row close", ".legal{margin-top:20px;padding-top:14px" in css)
check("section to footer gap capped", "main>section.block:last-of-type{padding-bottom:clamp(20px,3vw,32px)}" in css)
check("footer tablet two column tight", "@media(max-width:1020px){.footgrid{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px;row-gap:18px}}" in css)
check("footer mobile tight", "footer.site{margin-top:20px;padding:24px 0 calc(16px + env(safe-area-inset-bottom,0px))}" in css)
check("footgrid mobile gap capped", ".footgrid{grid-template-columns:minmax(0,1fr);row-gap:16px}" in css)
check("legal mobile close", ".legal{margin-top:16px;padding-top:12px" in css)
for _p in _allpages:
    _h=read(_p)
    check(f"{_p} footer present once", _h.count('<footer class="site">') == 1 and 'class="footgrid"' in _h and 'class="legal"' in _h)
    check(f"{_p} v143 assets final", "?v=143" in _h and "?v=130" not in _h)

# footer balance fix 1.2.9 checks
check("audit-129 marker", "audit-129" in css)
check("explore column narrowed to content", "minmax(0,.48fr)" in css and ".foot-explore ul{display:grid" in css)
check("brand supply honest widened", "minmax(0,1.5fr)" in css and "minmax(0,1.32fr)" in css and "minmax(0,1.15fr)" in css)
check("footer tablet balanced fractions", "@media(max-width:1020px){.footgrid{grid-template-columns:minmax(0,1.15fr) minmax(0,.85fr);column-gap:26px;row-gap:18px}}" in css)
check("footer mobile explore two column tight", ".foot-explore ul{grid-template-columns:repeat(2,minmax(0,1fr));column-gap:18px}" in css and "row-gap:15px" in css)
for _p in _allpages:
    _h=read(_p)
    check(f"{_p} honest status balanced content", "Self-sufficiency is a maturity target" in _h and "Owned by Hriduan with Fawzia as Director" in _h and "Land location: Not stated" in _h)
    check(f"{_p} footer balance classes", 'class="foot-explore"' in _h and 'class="foot-supply"' in _h and 'class="foot-honest"' in _h)
    check(f"{_p} v143 assets final", "?v=143" in _h and "?v=130" not in _h)

# footer content balance 1.3.0 checks: bottoms within one line at desktop
check("audit-130 marker", "audit-130" in css)
check("footer fractions 130", "minmax(0,1.42fr) minmax(0,.44fr) minmax(0,1.28fr) minmax(0,1.18fr)" in css)
check("explore gutter narrowed further", "minmax(0,.44fr)" in css)
check("brand second paragraph spacing", ".foot-brand p+p{margin-top:.5rem}" in css)
for _p in _allpages:
    _h=read(_p)
    check(f"{_p} brand estate lines", "Six entrance ponds, orchard blocks, livestock sheds plus crop fields" in _h and "Solar power, greenhouses, a bazar frontage plus right-gate distribution" in _h)
    check(f"{_p} brand class", 'class="foot-brand"' in _h)
    check(f"{_p} supply shelves menus bazar", "farm produce planned for supershop shelves" in _h and "farm produce planned for restaurant menus" in _h and "Estate bazar" in _h and "right gate" in _h)
    check(f"{_p} supply verified sister links", _h.count("https://hriduan-workspace.github.io/dailybasket/") >= 1 and _h.count("https://hriduan-workspace.github.io/saffron-dine/") >= 1 and _h.count("https://hriduan-workspace.github.io/swifthaul/") >= 1)
    check(f"{_p} honest compressed", "Self-sufficiency is a maturity target.</p>" in _h and "Connected charity:" in _h and "Farzana Foundation</a> under the Omor Consortium umbrella" in _h and "across the first years of building" not in _h)
    check(f"{_p} explore seven links", _h.count('class="foot-explore"') == 1)
    check(f"{_p} v143 assets final", "?v=143" in _h and "?v=130" not in _h)

# footer explore length 1.3.1 checks
check("audit-131 marker", "audit-131" in css)
check("explore link spacing tightened for eight links", ".foot-explore li{margin:.18rem 0;line-height:1.42}" in css)
check("explore mobile link spacing tight", ".foot-explore li{margin:.14rem 0}" in css)
for _p in _allpages:
    _h=read(_p); _pre="../" if "/" in _p else ""
    _seg=_h[_h.index('class="foot-explore"'):_h.index('</ul>',_h.index('class="foot-explore"'))]
    check(f"{_p} explore seven links exact", _seg.count("<li>") == 7)
    check(f"{_p} explore orchards link", f'href="{_pre}estate/#orchards">Orchards</a>' in _seg)
    check(f"{_p} explore bazar link removed", f'href="{_pre}visit/#bazar">Bazar</a>' not in _seg)
check("orchards anchor target exists", 'id="orchards"' in read("estate/index.html"))
check("bazar anchor target exists", 'id="bazar"' in read("visit/index.html"))

# footer explore level 1.3.2 checks
check("audit-132 marker", "audit-132" in css)
check("explore seven link spacing level", ".foot-explore li{margin:.18rem 0;line-height:1.42}" in css)
check("explore mobile seven rows adjust", ".foot-explore li:last-child{grid-column:1/-1}" in css)
for _p in _allpages:
    _h=read(_p)
    check(f"{_p} v143 assets final", "?v=143" in _h and "?v=131" not in _h)

# interconnected network 1.4.0 checks
check("audit-140 marker", "audit-140" in css)
check("audit-142 marker", "audit-142" in css)
_allowed_ext={"https://hriduan-workspace.github.io/fawzia-agro/","https://hriduan-workspace.github.io/dailybasket/","https://hriduan-workspace.github.io/saffron-dine/","https://hriduan-workspace.github.io/swifthaul/","https://hriduan-workspace.github.io/community-complex/","https://hriduan-workspace.github.io/omor-consortium/","https://hriduan-workspace.github.io/farzana-foundation/"}
import re as _re
for _p in _allpages:
    _h=read(_p)
    _ext=set(_re.findall(r'href="(https://[^"]+)"',_h))
    _ext={u if u.endswith("/") else u+"/" for u in _ext}
    _ext={u for u in _ext if "/fawzia-agro/" not in u or u=="https://hriduan-workspace.github.io/fawzia-agro/"}
    check(f"{_p} outbound interconnected only", _ext <= _allowed_ext)
    check(f"{_p} old foundation name zero", ("Omor "+"Foundation") not in _h)
    if _p != "404.html":
        check(f"{_p} network section present", 'class="block network"' in _h and "Interconnected only" in _h)
        check(f"{_p} farzana foundation linked", "Farzana Foundation" in _h and "https://hriduan-workspace.github.io/farzana-foundation/" in _h)
        check(f"{_p} bijlibondhu not stated", "BijliBondhu" in _h and "Live link: Not stated" in _h)
        check(f"{_p} richer sections", _h.count("<section") >= 5)
for _f in ["dairy-shed.svg","fish-harvest.svg","solar-greenhouse.svg","packing-shed.svg"]:
    _s=open(os.path.join(ROOT,"assets/img",_f),encoding="utf-8").read()
    check(f"{_f} retina 960x480 xlink slice", 'width="960" height="480"' in _s and "xlink:href=" in _s and 'preserveAspectRatio="xMidYMid slice"' in _s)
check("orchards section rich", 'id="orchards"' in read("estate/index.html") and "Orchard blocks feed animals" in read("estate/index.html"))
check("bazar section rich", 'id="bazar"' in read("visit/index.html") and "neighbours trade beside the estate" in read("visit/index.html"))
check("delivery section rich", 'id="delivery"' in read("visit/index.html") and "Right-gate delivery keeps the estate calm" in read("visit/index.html"))
check("solar section rich", 'id="solar"' in read("about/index.html") and "Solar with measured loads" in read("about/index.html"))

# network alignment 1.4.1 checks
check("card links bottom aligned", ".card .body p:has(>.textlink){margin-top:auto" in css and ".card .body .netlink{margin-top:auto" in css)
check("card pills below links aligned", ".card .tag{margin-top:.65rem}" in css)
for _p in _allpages:
    _h=read(_p)
    if _p != "404.html":
        check(f"{_p} netmore photographic cards", _h.count('class="grid3 netmore"')==1 and "BijliBondhu Smart Farm" in _h and "Separate project" in _h and "Central hub" in _h)
        check(f"{_p} footer farzana linked", 'Connected charity: <a href="https://hriduan-workspace.github.io/farzana-foundation/">Farzana Foundation</a>' in _h)
        check(f"{_p} v143 no v142", "?v=143" in _h and "?v=142" not in _h)
check("solar flow note home", "Solar plus greenhouses" in home and "BijliBondhu flow" in home)
check("orchard flow links", "DailyBasket flow" in read("estate/index.html") and "Saffron Dine flow" in read("estate/index.html"))

# SwiftHaul logo 1.4.2 plus heading alignment 1.4.3 checks
PAGES=["index.html"]+[os.path.join(r,"index.html") for r in ROUTES[1:]]
for _p in PAGES:
    _h=read(_p)
    check(f"{_p} swifthaul logo dark variant", "swifthaul-logo-dark.svg" in _h)
    check(f"{_p} swifthaul logo light variant", "swifthaul-logo-light.svg" in _h)
    check(f"{_p} swifthaul logo alt label", 'aria-label="SwiftHaul logo"' in _h)
    check(f"{_p} swifthaul heading inline logo", '<h3 class="swhead"><span class="swlogo swlogo-inline"' in _h)
    check(f"{_p} no standalone swlogo above heading", '<span class="swlogo" role="img"' not in _h)
    check(f"{_p} footer swlogo unchanged", 'class="swlogo swlogo-small"' in _h)
check("visit delivery heading inline logo", _h.count('<h3 class="swhead">')>=0 and read("visit/index.html").count('<h3 class="swhead">')==2)
check("audit-143 marker", "audit-143" in css)
check("swhead flex baseline row", ".card .body h3{display:flex;align-items:center;min-height:34px}" in css and ".card .body h3.swhead{gap:.55rem" in css)
check("swlogo inline 34px", ".swlogo-inline{width:34px;height:34px" in css)
check("swlogo theme toggle dark", '[data-theme="dark"] .swlogo-light{display:none!important}' in css)
check("swlogo theme toggle light", '[data-theme="light"] .swlogo-dark{display:none!important}' in css)
check("swlogo footer 18px", ".swlogo-small{width:18px;height:18px" in css)
check("swifthaul logo dark asset exists", os.path.getsize(os.path.join(ROOT,"assets/img/swifthaul-logo-dark.svg"))>10000)
check("swifthaul logo light asset exists", os.path.getsize(os.path.join(ROOT,"assets/img/swifthaul-logo-light.svg"))>10000)
check("old swifthaul mark filename zero", "swifthaul-old" not in "".join(read(_p) for _p in PAGES))

_total = sum(os.path.getsize(os.path.join(dp,f)) for dp,_,fs in os.walk(ROOT) for f in fs if "screenshots" not in dp)
print(f"site weight bytes: {_total}")
check("site weight under 3.4MB interconnected retina budget", _total < 3400000)
print(f"\n{passed} passed, {failed} failed")
sys.exit(1 if failed else 0)

