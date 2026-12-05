#!/usr/bin/env python3
"""Prova il sito generato come lo servirebbe Cloudflare Pages: cartelle con index.html, 404.html per il resto."""
import functools, http.server, json, re, socketserver, sys, threading
from pathlib import Path

DIST = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "dist").resolve()


class H(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def send_head(self):
        p = self.path.split("?")[0].split("#")[0]
        f = DIST / p.lstrip("/")
        if p.endswith("/") and (f / "index.html").exists() or f.is_file():
            return super().send_head()
        if not p.endswith("/") and (f / "index.html").exists():
            self.send_response(308); self.send_header("Location", p + "/"); self.end_headers(); return None
        body = (DIST / "404.html").read_bytes()
        self.send_response(404); self.send_header("Content-Type", "text/html; charset=utf-8"); self.send_header("Content-Length", str(len(body))); self.end_headers()
        self.wfile.write(body); return None


srv = socketserver.ThreadingTCPServer(("127.0.0.1", 0), functools.partial(H, directory=str(DIST)))
threading.Thread(target=srv.serve_forever, daemon=True).start()
B = f"http://127.0.0.1:{srv.server_address[1]}"
from playwright.sync_api import sync_playwright

fails, errs, sent = [], [], []
def ok(c, m):
    print(("OK   " if c else "FAIL ") + m, len(errs))
    if not c: fails.append(m)

with sync_playwright() as pw:
    br = pw.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
    ctx = br.new_context(viewport={"width": 1366, "height": 900}, locale="it-IT")
    # moduli con chiavi di prova, invii intercettati
    def doc(route):
        r = route.fetch(); body = r.text()
        if "text/html" in r.headers.get("content-type", ""):
            body = body.replace("const FORMS = { web3: null, forminit: null };", "const FORMS = { web3: 'TEST', forminit: 'TESTFORM' };")
        route.fulfill(response=r, body=body)
    ctx.route(re.compile(r"^http://127\.0\.0\.1:\d+/[^.]*$"), doc)
    ctx.route("https://api.web3forms.com/submit", lambda r: (sent.append(("web3", r.request.post_data)), r.fulfill(status=200, content_type="application/json", body='{"success":true}')))
    ctx.route(re.compile(r"https://forminit\.com/f/.*"), lambda r: (sent.append(("forminit", len(r.request.post_data_buffer or b""))), r.fulfill(status=200, content_type="application/json", body='{"success":true}')))
    ctx.route(re.compile(r"^https?://(?!127\.0\.0\.1|api\.web3forms|forminit)"), lambda r: r.abort())
    pg = ctx.new_page()
    pg.on("pageerror", lambda e: errs.append(pg.url + " " + str(e) + " " + (e.stack or "")[:400]))

    pg.goto(B + "/")
    ok(pg.title().startswith("Caseitalia Group"), "home: titolo")
    ok(pg.locator("#fgrid > div").count() == 5, f"home: footer senza doppioni ({pg.locator('#fgrid > div').count()})")
    ok(pg.locator("#lc option").count() == pg.evaluate("new Set([...document.querySelectorAll('#lc option')].map(o=>o.textContent)).size"), "filtro comuni senza doppioni")
    ok(pg.locator('a[href^="#immobil"], a[href^="#agenzia"], a[href="#home"]').count() == 0, "nessun link #pagina rimasto")
    pg.locator(".hdr a[href='/immobili/vendita/']").first.dispatch_event("click")
    pg.wait_for_timeout(400)
    ok(pg.url.endswith("/immobili/vendita/") and "vendita" in pg.title(), f"menu Vendita -> {pg.url}")
    n = pg.locator("#lgrid .lc").count(); ok(n >= 10, f"elenco vendita: {n} annunci")
    pg.locator("#lgrid .lc h3 a").first.click(); pg.wait_for_timeout(700)
    ok("/immobile/" in pg.url and "Caseitalia" in pg.title(), f"apertura annuncio -> {pg.url}")
    ok(pg.locator("#dmap.leaflet-container").count() == 1, "mappa annuncio inizializzata")
    can = pg.evaluate("document.querySelector('link[rel=canonical]').href"); ok(can.endswith(pg.url.replace(B, "")), "canonical aggiornato")
    pg.go_back(); pg.wait_for_timeout(500); ok(pg.url.endswith("/immobili/vendita/") and pg.locator("#view-list").is_visible(), "tasto indietro")

    for path in ["/immobile/attico-rivoli/", "/agenzie/rosta/", "/mappa/", "/chi-siamo/", "/privacy/", "/news/"]:
        r = pg.goto(B + path); pg.wait_for_timeout(600)
        ok(r.status == 200 and len(errs) == 0, f"apertura diretta {path} ({r.status})")
    ok(pg.locator("#ngrid .nw").count() == 16, "news: 16 articoli")
    pg.goto(B + "/immobile/attico-rivoli/"); pg.wait_for_timeout(600)
    ok(pg.locator("#item h1").inner_text().startswith("Attico"), "annuncio: titolo h1")
    ok(pg.locator("#dmap .leaflet-pane").count() > 0, "annuncio: mappa ricreata dopo HTML pronto")
    ld = pg.evaluate("JSON.parse(document.querySelector('script[type=\"application/ld+json\"]').textContent)")
    ok(ld["@graph"][0]["@type"] == "RealEstateListing", "dati strutturati annuncio")

    r = pg.goto(B + "/pagina-che-non-esiste/"); pg.wait_for_timeout(400)
    ok(r.status == 404 and "non trovata" in pg.title(), "404")
    pg.goto(B + "/#immobile-trilocale-rosta"); pg.wait_for_timeout(500)
    ok(pg.url.endswith("/immobile/trilocale-rosta/"), f"vecchio link con # -> {pg.url}")
    pg.goto(B + "/chi-siamo/"); pg.wait_for_timeout(300); pg.evaluate("history.pushState(null,'','/chi-siamo/')")
    pg.evaluate("(()=>{const a=document.createElement('a');a.href='/#agenzie';a.textContent='x';document.body.appendChild(a);a.click()})()"); pg.wait_for_timeout(500)
    ok(pg.locator("#view-home").is_visible() and pg.url.endswith("/#agenzie"), "link a sezione della home da un'altra pagina")

    # moduli
    pg.goto(B + "/contatti/"); pg.wait_for_timeout(300)
    f = pg.locator("#conf")
    f.locator("[name=nome]").fill("Mario"); f.locator("[name=cognome]").fill("Rossi"); f.locator("[name=tel]").fill("3331234567")
    f.locator("[name=msg]").fill("Prova messaggio"); f.locator("[name=privacy]").check()
    f.locator("[type=submit]").click(); pg.wait_for_timeout(600)
    ok(any(k == "web3" for k, _ in sent) and "ricevuto" in pg.locator("#conok").inner_text(), "modulo contatti inviato")
    pg.goto(B + "/immobile/trilocale-rosta/"); pg.wait_for_timeout(400)
    pg.locator("#item [data-visit]").first.click(); pg.wait_for_timeout(300)
    pg.locator("#vmnext").click(); pg.wait_for_timeout(200)
    pg.locator("#vmf [name=nome]").fill("Anna Bianchi"); pg.locator("#vmf [name=telefono]").fill("3337654321"); pg.locator("#vmf [name=privacy]").check()
    before = len(sent); pg.locator("#vmnext").click(); pg.wait_for_timeout(600)
    ok(len(sent) == before + 1 and "TEST" in sent[-1][1] and "Rif." in sent[-1][1], "richiesta visita inviata")
    ok(pg.locator("#vmwa").is_hidden(), "visita: niente WhatsApp dopo invio riuscito")
    pg.goto(B + "/entra-nel-gruppo/"); pg.wait_for_timeout(300)
    c = pg.locator("#cand")
    for k, v in {"nome": "Luca", "cognome": "Verdi", "nascita": "1995-04-02", "comune": "Rivoli", "tel": "3331112222"}.items(): c.locator(f"[name={k}]").fill(v)
    c.locator("[name=prov]").select_option("Torino"); c.locator("[name=sesso]").select_option("Maschio")
    c.locator("[name=studio]").select_option(index=2); c.locator("[name=occ]").select_option(index=1); c.locator("[name=privacy]").check()
    Path("/tmp/cv.pdf").write_bytes(b"%PDF-1.4 prova")
    c.locator("[name=cv]").set_input_files("/tmp/cv.pdf")
    c.locator("[type=submit]").click(); pg.wait_for_timeout(700)
    ok(any(k == "forminit" for k, _ in sent) and "ricevuto" in pg.locator("#cok").inner_text(), "candidatura con CV inviata")

    # telefono
    m = br.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True, locale="it-IT")
    m.route(re.compile(r"^https?://(?!127\.0\.0\.1)"), lambda r: r.abort())
    mp = m.new_page(); mp.on("pageerror", lambda e: errs.append(mp.url + " " + str(e)))
    for path in ["/", "/immobili/vendita/", "/immobile/attico-rivoli/", "/agenzie/ivrea/", "/entra-nel-gruppo/", "/privacy/"]:
        mp.goto(B + path); mp.wait_for_timeout(500)
        w = mp.evaluate("document.documentElement.scrollWidth")
        ok(w <= 390, f"telefono {path}: nessuno scroll orizzontale ({w}px)")
    mp.goto(B + "/immobile/attico-rivoli/"); mp.wait_for_timeout(500); mp.screenshot(path="/tmp/m-annuncio.png")
    mp.goto(B + "/"); mp.wait_for_timeout(800); mp.screenshot(path="/tmp/m-home.png")
    pg.goto(B + "/"); pg.wait_for_timeout(900); pg.evaluate("document.getElementById('recensioni').scrollIntoView()"); pg.wait_for_timeout(600); pg.screenshot(path="/tmp/d-recensioni.png")
    br.close()
srv.shutdown()
ok(not errs, "nessun errore JavaScript" + ("" if not errs else ": " + "; ".join(sorted(set(errs)))))
print(f"\n{len(fails)} problemi")
sys.exit(1 if fails else 0)
