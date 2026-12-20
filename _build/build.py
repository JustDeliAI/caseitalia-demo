#!/usr/bin/env python3
"""Costruisce il sito definitivo di Caseitalia partendo dalla bozza (index.html).

    python3 _build/build.py                 # versione di prova: Google non la indicizza
    python3 _build/build.py --live          # versione per il dominio vero
    python3 _build/build.py --out /percorso # cartella di uscita (di default _build/dist)

Cosa fa: indirizzi veri per ogni pagina (/immobili/vendita/, /immobile/<nome>/, ...),
ogni pagina già pronta in HTML con titolo, descrizione, anteprima per WhatsApp e social
e dati strutturati per Google; sitemap, robots, redirect dai vecchi indirizzi del sito
attuale, font caricati dal sito stesso, pagine privacy e cookie.
La bozza (index.html) resta la fonte: si modifica lei e si rilancia questo script.
"""
import functools, http.server, json, re, shutil, socketserver, sys, threading
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
B = ROOT / "_build"
sys.path.insert(0, str(B))
from legal import LEGAL  # noqa: E402

args = sys.argv[1:]
LIVE = "--live" in args
OUT = Path(args[args.index("--out") + 1]).resolve() if "--out" in args else B / "dist"
SITE = "https://www.caseitaliagroup.com"

s = (ROOT / "index.html").read_text(encoding="utf-8")


def rep(a, b, n=1):
    global s
    c = s.count(a)
    if c != n:
        sys.exit(f"ERRORE: atteso {n} volte, trovato {c}: {a[:100]!r}")
    s = s.replace(a, b)


# ---------- testa della pagina ----------
rep('<title>Caseitalia Group, bozza sito</title>',
    '<title>Caseitalia Group</title>\n<link rel="icon" type="image/png" href="/img/favicon.png">\n<link rel="apple-touch-icon" href="/img/favicon.png">')
s = re.sub(r'<link rel="preconnect" href="https://fonts\.g[^"]+"[^>]*>\n', '', s)
rep('<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@400;500;700;900&family=Playfair+Display:wght@800&family=Michroma&display=swap" rel="stylesheet">',
    '<link rel="preload" href="/fonts/roboto-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="stylesheet" href="/fonts/fonts.css">')

# ---------- percorsi delle risorse: da relativi ad assoluti ----------
s = re.sub(r'''(["'(])(img|js|frames)/''', r'\1/\2/', s)

# ---------- privacy e cookie: pagine del sito, non più del vecchio dominio ----------
rep('https://www.caseitaliagroup.com/ita/privacy-policy-lavora', '/privacy-candidature/')
rep('https://www.caseitaliagroup.com/ita/privacy-policy', '/privacy/', 8)
rep('https://cdn.ssd.it/cookie_law/main/info_cookies.php', '/cookie/')
rep('<span>Bozza del nuovo sito: immobili e foto di esempio.</span>', '')

# ---------- pagina per i testi legali ----------
rep('<main id="view-soon" hidden>', '''<main id="view-legal" hidden>
  <div class="banner" style="background-image:url(/img/tutela2.webp)"><div class="wrap"><h1 id="legt">Privacy</h1><p class="crumbs"><a href="#home">Home</a> › <span id="legc">Privacy</span></p></div></div>
  <div class="wrap band"><div class="legaltxt" id="legbody"></div></div>
</main>
<main id="view-soon" hidden>''')
rep('</style>', '''.legaltxt{max-width:780px;margin:0 auto;color:var(--soft)}
.legaltxt .lead{font-size:18px;color:var(--ink)}
.legaltxt h2{font-size:22px;font-weight:500;color:var(--blue);margin:34px 0 10px}
.legaltxt p{margin:0 0 12px}
.legaltxt a{color:var(--blue)}
</style>''')

# ---------- script: router a percorsi veri, meta, pagine legali ----------
prod = (B / "prod.js").read_text(encoding="utf-8")
prod = prod.replace("__LIVE__", "true" if LIVE else "false").replace("__LEGAL__", json.dumps(LEGAL, ensure_ascii=False))
prod += "  window.__routes = () => Object.keys(PATHS).map(keyPath).concat(I.map((i) => '/immobile/' + i.s + '/'), SEDI.map((s) => '/agenzie/' + s.k + '/'));\n  window.__noindex = NOINDEX.map(keyPath).filter(Boolean);\n\n"
rep("  // ROUTING\n", prod + "  // ROUTING\n")
rep("events: 'view-events' };", "events: 'view-events', legal: 'view-legal' };")
rep("  const go = (h) => { if (location.hash === '#' + h) onHash(); else location.hash = h; };", "  const go = (h) => nav(h);")
rep("  function onHash() {", "  function onHash(hh) {")
rep("    const h = decodeURIComponent(location.hash.slice(1));", "    const h = hh !== undefined ? hh : curKey();")
rep("    else if (SOON[h]) {", """    else if (LEGAL[h]) { show('legal'); drawLegal(h); top(); }
    else if (h === '404') { show('soon'); $('soont').textContent = 'Pagina non trovata'; $('soonc').textContent = 'Pagina non trovata'; $('soonh').textContent = 'Questa pagina non c’è più'; $('soonp').textContent = 'Forse l’immobile è stato venduto o affittato, oppure l’indirizzo è cambiato. Guarda gli immobili disponibili o torna alla home.'; top(); }
    else if (SOON[h]) {""")
rep("  addEventListener('hashchange', onHash);\n  onHash();", """  { const lh = decodeURIComponent(location.hash.slice(1)), lp = lh && keyPath(lh); if (lp && location.pathname === '/') history.replaceState(null, '', lp); }
  fixLinks(document.body);
  { const h = curKey(); onHash(h); setMeta(h); }""")
# niente doppioni quando la pagina arriva già pronta in HTML
rep("  $('fgrid').insertAdjacentHTML('beforeend', ", "  if (!$('fgrid').dataset.gen) $('fgrid').dataset.gen = 1, $('fgrid').insertAdjacentHTML('beforeend', ")
rep("  $('lc').insertAdjacentHTML('beforeend', ", "  if (!$('lc').dataset.gen) $('lc').dataset.gen = 1, $('lc').insertAdjacentHTML('beforeend', ")
rep("  $('ly').insertAdjacentHTML('beforeend', ", "  if (!$('ly').dataset.gen) $('ly').dataset.gen = 1, $('ly').insertAdjacentHTML('beforeend', ")
rep("""const a = e.target.closest('[data-geo],a[href="#intorno"]');""", """const a = e.target.closest('[data-geo],a[href="#intorno"],a[href="/intorno-a-te/"]');""")

# ---------- cartella di uscita ----------
if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(parents=True)
for d in ("img", "js", "frames"):
    shutil.copytree(ROOT / d, OUT / d)
(OUT / "fonts").mkdir()
for f in (B / "fonts").glob("*.woff2"):
    shutil.copy(f, OUT / "fonts" / f.name)
LAT = "U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD"
EXT = "U+0100-02BA, U+02BD-02C5, U+02C7-02CC, U+02CE-02D7, U+02DD-02FF, U+0304, U+0308, U+0329, U+1D00-1DBF, U+1E00-1E9F, U+1EF2-1EFF, U+2020, U+20A0-20AB, U+20AD-20C0, U+2113, U+2C60-2C7F, U+A720-A7FF"
css = []
for fam, file, w in [("Roboto", "roboto", 400), ("Roboto", "roboto", 500), ("Roboto", "roboto", 700), ("Roboto", "roboto", 900),
                     ("Playfair Display", "playfair-display", 800), ("Michroma", "michroma", 400)]:
    for sub, rng in (("latin-ext", EXT), ("latin", LAT)):
        css.append(f"@font-face{{font-family:'{fam}';font-style:normal;font-weight:{w};font-display:swap;src:url(/fonts/{file}-{sub}-{w}-normal.woff2) format('woff2');unicode-range:{rng}}}")
(OUT / "fonts" / "fonts.css").write_text("\n".join(css) + "\n", encoding="utf-8")

TEMPLATE = OUT / "_shell.html"
TEMPLATE.write_text(s, encoding="utf-8")

# ---------- server locale per generare le pagine ----------
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_head(self):
        p = self.path.split("?")[0].split("#")[0]
        if not re.search(r"\.\w{2,5}$", p):
            self.path = "/_shell.html"
        return super().send_head()


srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(H, directory=str(OUT)))
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
BASE = f"http://127.0.0.1:{port}"

from playwright.sync_api import sync_playwright  # noqa: E402

CLEAN = """() => {
  document.querySelectorAll('.leaflet-container').forEach((el) => {
    el.className = el.className.split(/\\s+/).filter((c) => c && !c.startsWith('leaflet')).join(' ');
    el.innerHTML = ''; el.removeAttribute('tabindex'); delete el.dataset.done;
    el.style.removeProperty('position'); el.style.removeProperty('outline');
    if (!el.getAttribute('style')) el.removeAttribute('style');
  });
  document.querySelectorAll('.lf.off').forEach((el) => el.classList.remove('off'));
  document.querySelectorAll('.pegghost').forEach((el) => el.remove());
  const t = document.getElementById('toast'); if (t) t.classList.remove('on');
}"""

errors = []
pages = {}
with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = br.new_context(viewport={"width": 1366, "height": 900}, geolocation={"latitude": 45.0688, "longitude": 7.4648}, permissions=["geolocation"], locale="it-IT")
    ctx.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda r: r.abort())
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errors.append(str(e)))
    pg.goto(BASE + "/")
    routes = pg.evaluate("window.__routes()")
    noindex = pg.evaluate("window.__noindex")
    for path in routes + ["/questa-pagina-non-esiste/"]:
        pg.goto(BASE + path)
        pg.wait_for_timeout(500)
        pg.evaluate(CLEAN)
        html = "<!DOCTYPE html>\n" + pg.evaluate("document.documentElement.outerHTML") + "\n"
        title = pg.title()
        if path == "/questa-pagina-non-esiste/":
            (OUT / "404.html").write_text(html, encoding="utf-8")
        else:
            dst = OUT / path.strip("/") / "index.html" if path != "/" else OUT / "index.html"
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(html, encoding="utf-8")
        pages[path] = title

    # immagini generate: logo, favicon, anteprima per social
    logo = re.search(r'<symbol id="logo" viewBox="0 0 520 84">(.*?)</symbol>', s, re.S).group(1)
    fonts = f"<link rel='stylesheet' href='{BASE}/fonts/fonts.css'>"
    pg.set_viewport_size({"width": 1040, "height": 168})
    pg.set_content(f"<html><head>{fonts}</head><body style='margin:0;background:transparent'><svg width='1040' height='168' viewBox='0 0 520 84'>{logo}</svg></body></html>")
    pg.wait_for_timeout(600)
    pg.screenshot(path=str(OUT / "img" / "logo.png"), omit_background=True)
    pg.set_viewport_size({"width": 192, "height": 192})
    pg.set_content(f"<html><body style='margin:0;background:transparent'><svg width='192' height='192' viewBox='0 -18 128 128'>{logo}</svg></body></html>")
    pg.screenshot(path=str(OUT / "img" / "favicon.png"), omit_background=True)
    pg.set_viewport_size({"width": 1200, "height": 630})
    pg.set_content(f"""<html><head>{fonts}</head><body style="margin:0;width:1200px;height:630px;background:url({BASE}/img/h-torino-mole.webp) center 40%/cover;font-family:Roboto">
      <div style="position:absolute;left:0;right:0;bottom:0;height:260px;background:linear-gradient(transparent,#000a)"></div>
      <div style="position:absolute;left:48px;bottom:48px;background:#fff;border-radius:18px;padding:22px 28px 18px;box-shadow:0 8px 30px #0005">
        <svg width="460" height="74" viewBox="0 0 520 84">{logo}</svg>
        <div style="margin-top:8px;font-size:22px;color:#1B2B36">Agenzie immobiliari a Rosta, Rivoli, Alpignano e Ivrea</div></div></body></html>""")
    pg.wait_for_timeout(900)
    pg.screenshot(path=str(OUT / "img" / "og-caseitalia.jpg"), type="jpeg", quality=85)
    br.close()
srv.shutdown()
TEMPLATE.unlink()

# anteprime JPG 1200x630 per WhatsApp e social (alcune app non leggono il webp)
from PIL import Image  # noqa: E402
(OUT / "img" / "og").mkdir(exist_ok=True)
for p in routes:
    m = re.match(r"^/immobile/([^/]+)/$", p)
    if not m:
        continue
    im = Image.open(ROOT / "img" / f"{m.group(1)}-1.webp").convert("RGB")
    w, h = im.size
    nh = round(w * 630 / 1200)
    if nh <= h:
        top = (h - nh) // 2
        im = im.crop((0, top, w, top + nh))
    else:
        nw = round(h * 1200 / 630)
        left = (w - nw) // 2
        im = im.crop((left, 0, left + nw, h))
    im.resize((1200, 630), Image.LANCZOS).save(OUT / "img" / "og" / f"{m.group(1)}.jpg", quality=82, optimize=True)

# ---------- sitemap, robots, redirect, header ----------
today = date.today().isoformat()
urls = [p for p in routes if p not in noindex]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{today}</lastmod></url>\n" for p in urls) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n" if LIVE else "User-agent: *\nDisallow: /\n", encoding="utf-8")

# dai vecchi indirizzi di caseitaliagroup.com alle pagine nuove (301 = spostata per sempre)
OLD = [
    ("/ita", "/"), ("/ita/", "/"), ("/ita/home", "/"),
    ("/ita/immobili-vendita", "/immobili/vendita/"), ("/ita/immobili-affitto", "/immobili/affitto/"),
    ("/ita/immobili-commerciali", "/immobili/commerciali/"), ("/ita/immobili-pregio", "/immobili/prestigio/"),
    ("/ita/immobili-costruzioni", "/immobili/nuove-costruzioni/"), ("/ita/immobili-recenti", "/immobili/"),
    ("/ita/vendere", "/vendi-immobile/"), ("/ita/vendi_immobile", "/vendi-immobile/"), ("/ita/comprare", "/comprare/"),
    ("/ita/lascia-richiesta", "/lascia-una-richiesta/"), ("/ita/chi-siamo", "/chi-siamo/"),
    ("/ita/lavora-con-noi", "/entra-nel-gruppo/"), ("/ita/contatti", "/contatti/"), ("/ita/servizi", "/servizi/"),
    ("/ita/agenzia/1-Rosta", "/agenzie/rosta/"), ("/ita/agenzia/3-Alpignano", "/agenzie/alpignano/"),
    ("/ita/agenzia/4-Ivrea", "/agenzie/ivrea/"), ("/ita/agenzia/5-Rivoli", "/agenzie/rivoli/"),
    ("/ita/news", "/news/"), ("/ita/eventi", "/eventi/"),
    ("/ita/privacy-policy", "/privacy/"), ("/ita/privacy-policy-lavora", "/privacy-candidature/"),
    ("/ita/informazioni-societarie", "/contatti/"),
    ("/ita/immobile/*", "/immobili/"), ("/ita/elenco-immobili/*", "/immobili/"), ("/ita/news/*", "/news/"),
]
(OUT / "_redirects").write_text("# vecchi indirizzi del sito attuale -> pagine nuove\n" + "".join(f"{a} {b} 301\n" for a, b in OLD), encoding="utf-8")
(OUT / "_headers").write_text("""/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=(self)
/img/*
  Cache-Control: public, max-age=2592000
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/js/*
  Cache-Control: public, max-age=2592000
""", encoding="utf-8")

print(f"Pagine generate: {len(pages)} in {OUT}  (live: {LIVE})")
for p, t in pages.items():
    print(f"  {p:45} {t}")
if errors:
    print("ERRORI JS:", *sorted(set(errors)), sep="\n  ")
    sys.exit(1)
