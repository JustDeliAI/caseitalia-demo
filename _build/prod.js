  // ===== SITO DEFINITIVO: indirizzi veri per ogni pagina, titoli e anteprime per Google e WhatsApp =====
  const LIVE = __LIVE__; // false finché il sito non è sul dominio vero: Google non lo indicizza
  const SITE = 'https://www.caseitaliagroup.com';
  const PATHS = { home: '/', immobili: '/immobili/', 'immobili-vendita': '/immobili/vendita/', 'immobili-affitto': '/immobili/affitto/', 'immobili-commerciali': '/immobili/commerciali/', 'immobili-prestigio': '/immobili/prestigio/', 'immobili-costruzioni': '/immobili/nuove-costruzioni/', 'immobili-off-market': '/immobili/off-market/', comprare: '/comprare/', 'lascia-richiesta': '/lascia-una-richiesta/', contatti: '/contatti/', news: '/news/', eventi: '/eventi/', mappa: '/mappa/', intorno: '/intorno-a-te/', salvati: '/case-salvate/', servizi: '/servizi/', 'chi-siamo': '/chi-siamo/', 'entra-nel-gruppo': '/entra-nel-gruppo/', 'vendi-immobile': '/vendi-immobile/', privacy: '/privacy/', 'privacy-candidature': '/privacy-candidature/', cookie: '/cookie/' };
  const ALIAS = { blog: 'news', vendere: 'vendi-immobile', 'off-market': 'immobili-off-market' };
  const REV = Object.fromEntries(Object.entries(PATHS).map(([k, v]) => [v, k]));
  const keyPath = (h) => { h = ALIAS[h] || h; if (h.startsWith('immobile-')) return BY[h.slice(9)] ? '/immobile/' + h.slice(9) + '/' : null; if (h.startsWith('agenzia-') && SEDE[h.slice(8)]) return '/agenzie/' + h.slice(8) + '/'; return PATHS[h] || null; };
  const pathKey = (p) => { p = p.replace(/index\.html$/, ''); if (!p.endsWith('/')) p += '/'; let m; if ((m = p.match(/^\/immobile\/([^/]+)\/$/)) && BY[m[1]]) return 'immobile-' + m[1]; if ((m = p.match(/^\/agenzie\/([^/]+)\/$/)) && SEDE[m[1]]) return 'agenzia-' + m[1]; return REV[p] || '404'; };
  const homeAnchor = (h) => !!h && !!$(h) && $('view-home').contains($(h));
  const curKey = () => { const k = pathKey(location.pathname); return k === 'home' ? decodeURIComponent(location.hash.slice(1)) : k; };

  // titoli e descrizioni
  const META_D = 'Caseitalia: agenzie immobiliari a Rosta, Rivoli, Alpignano e Ivrea. Case in vendita e in affitto, valutazione gratuita, mutui, architetto in sede e assistenza fino al rogito.';
  const META = {
    home: ['Caseitalia Group · Agenzie immobiliari a Rosta, Rivoli, Alpignano e Ivrea', META_D],
    immobili: ['Immobili in vendita e in affitto · Caseitalia', 'Case, appartamenti, ville e locali in vendita e in affitto nella zona ovest di Torino e a Ivrea, con le agenzie Caseitalia.'],
    'immobili-vendita': ['Case in vendita a Rosta, Rivoli, Alpignano e Ivrea · Caseitalia', 'Appartamenti, ville, case indipendenti e cascine in vendita con le agenzie Caseitalia nella zona ovest di Torino e a Ivrea.'],
    'immobili-affitto': ['Case in affitto · Caseitalia', 'Appartamenti, loft e locali commerciali in affitto con le agenzie Caseitalia di Rosta, Rivoli, Alpignano e Ivrea.'],
    'immobili-commerciali': ['Immobili commerciali e attività · Caseitalia', 'Locali commerciali, negozi e attività avviate in vendita e in affitto con Caseitalia.'],
    'immobili-prestigio': ['Immobili di prestigio · Caseitalia', 'Ville, cascine e attici di pregio in vendita con Caseitalia nella zona ovest di Torino.'],
    'immobili-costruzioni': ['Nuove costruzioni · Caseitalia', 'Case di nuova costruzione in classe energetica alta, in vendita con Caseitalia.'],
    'immobili-off-market': ['Immobili off market · Caseitalia', 'Immobili non ancora pubblicati, senza foto o seguiti con altre agenzie: dicci cosa cerchi e le agenzie Caseitalia te li propongono per prime.'],
    comprare: ['Comprare casa · Caseitalia', 'Come Caseitalia ti accompagna nell’acquisto della casa, dalla ricerca al rogito.'],
    'lascia-richiesta': ['Lascia una richiesta · Caseitalia', 'Dicci che casa cerchi o che immobile vuoi vendere: ti ricontatta l’agenzia Caseitalia più vicina.'],
    contatti: ['Contatti · Caseitalia', 'Indirizzi, telefoni, email e orari delle agenzie Caseitalia di Rosta, Rivoli, Alpignano e Ivrea.'],
    news: ['News · Caseitalia', 'Mercato immobiliare, mutui, fisco e consigli per chi compra e vende casa, dal blog di Caseitalia.'],
    eventi: ['Eventi · Caseitalia', 'Gli eventi di Caseitalia.'],
    mappa: ['Cerca casa sulla mappa · Caseitalia', 'Gli immobili Caseitalia sulla mappa della zona.'],
    intorno: ['Case intorno a te · Caseitalia', 'Gli immobili Caseitalia più vicini a dove ti trovi.'],
    salvati: ['Le tue case salvate · Caseitalia', 'Le case che hai salvato con il cuore.'],
    servizi: ['Servizi · Caseitalia', 'Valutazione, consulenza mutui, architetto in sede, notaio e aste: i servizi di Caseitalia per chi compra e vende casa.'],
    'chi-siamo': ['L’azienda · Caseitalia', 'Caseitalia: più di 25 anni di attività e 4 agenzie immobiliari tra Rosta, Rivoli, Alpignano e Ivrea.'],
    'entra-nel-gruppo': ['Entra nel gruppo · Lavora con Caseitalia', 'Vuoi lavorare nel settore immobiliare? Candidati per entrare nel gruppo Caseitalia.'],
    'vendi-immobile': ['Vendi casa con Caseitalia', 'Vuoi vendere o affittare un immobile? Compila il modulo e ti contatta un agente Caseitalia.'],
    privacy: ['Privacy policy · Caseitalia', 'Informativa sul trattamento dei dati personali del sito Caseitalia.'],
    'privacy-candidature': ['Privacy candidature · Caseitalia', 'Informativa sul trattamento dei dati personali di chi si candida a Caseitalia.'],
    cookie: ['Cookie policy · Caseitalia', 'Quali cookie e strumenti simili usa il sito Caseitalia.'],
    404: ['Pagina non trovata · Caseitalia', 'La pagina che cerchi non c’è più.'],
  };
  const NOINDEX = ['mappa', 'intorno', 'salvati', '404'];
  const cut = (s, n = 158) => s.length <= n ? s : s.slice(0, s.lastIndexOf(' ', n - 1)) + '…';
  const sedeLD = (s) => ({ '@type': 'RealEstateAgent', '@id': SITE + '/agenzie/' + s.k + '/#agenzia', name: 'Caseitalia ' + s.c, url: SITE + '/agenzie/' + s.k + '/', telephone: '+39 ' + s.t, email: s.m, image: SITE + '/img/tutela2.webp', address: { '@type': 'PostalAddress', streetAddress: s.a, addressLocality: s.c, addressRegion: 'TO', addressCountry: 'IT' }, geo: { '@type': 'GeoCoordinates', latitude: s.lat, longitude: s.lng }, openingHours: ['Mo-Fr 09:00-12:30', 'Mo-Fr 15:00-19:00', 'Sa 09:00-12:30'], parentOrganization: { '@id': SITE + '/#org' } });
  const ORG = { '@type': 'Organization', '@id': SITE + '/#org', name: 'Caseitalia Group', url: SITE + '/', logo: SITE + '/img/logo.png', vatID: 'IT11129840010' };
  const metaOf = (h) => {
    if (h.startsWith('immobile-') && BY[h.slice(9)]) {
      const i = BY[h.slice(9)];
      return { t: `${i.t} ${aC(i.c)}, ${eur(i)} · Caseitalia`, d: cut(`${TIPI[i.y]} ${i.k === 'vendita' ? 'in vendita' : 'in affitto'} ${aC(i.c)}, ${i.mq} m², ${plur(i.l, 'locale', 'locali')}. ${i.d}`), img: '/img/og/' + i.s + '.jpg',
        ld: [{ '@type': 'RealEstateListing', name: `${i.t} ${aC(i.c)}`, description: i.d, url: SITE + keyPath(h), image: [1, 2, 3].map((n) => SITE + ph(i, n)), offers: { '@type': 'Offer', price: i.p, priceCurrency: 'EUR', businessFunction: i.k === 'vendita' ? 'http://purl.org/goodrelations/v1#Sell' : 'http://purl.org/goodrelations/v1#LeaseOut', seller: { '@id': SITE + '/agenzie/' + i.sede + '/#agenzia' } } }, sedeLD(SEDE[i.sede])] };
    }
    if (h.startsWith('agenzia-') && SEDE[h.slice(8)]) { const s = SEDE[h.slice(8)]; return { t: `Agenzia immobiliare ${aC(s.c)} · Caseitalia`, d: `Caseitalia ${s.c}, ${s.a}. Tel. ${s.t}. Case in vendita e in affitto ${aC(s.c)} e dintorni, valutazioni gratuite.`, ld: [sedeLD(s), ORG] }; }
    const k = META[h] ? h : (h === '' || homeAnchor(h) ? 'home' : '404');
    return { t: META[k][0], d: META[k][1], ld: k === 'home' ? [ORG].concat(SEDI.map(sedeLD)) : k === 'contatti' ? SEDI.map(sedeLD) : null, k };
  };
  const tag = (sel, make) => { let e = document.head.querySelector(sel); if (!e) { e = make(); document.head.appendChild(e); } return e; };
  const setM = (attr, key, val) => tag(`meta[${attr}="${key}"]`, () => { const m = document.createElement('meta'); m.setAttribute(attr, key); return m; }).setAttribute('content', val);
  const setMeta = (h) => {
    const m = metaOf(h), key = m.k || h, path = keyPath(key) || (key === 'home' ? '/' : location.pathname);
    document.title = m.t;
    setM('name', 'description', m.d);
    setM('name', 'robots', LIVE && !NOINDEX.includes(key) ? 'index, follow' : 'noindex, nofollow');
    tag('link[rel="canonical"]', () => { const l = document.createElement('link'); l.rel = 'canonical'; return l; }).href = SITE + path;
    setM('property', 'og:type', h.startsWith('immobile-') ? 'article' : 'website');
    setM('property', 'og:site_name', 'Caseitalia Group');
    setM('property', 'og:locale', 'it_IT');
    setM('property', 'og:title', m.t);
    setM('property', 'og:description', m.d);
    setM('property', 'og:url', SITE + path);
    setM('property', 'og:image', SITE + (m.img || '/img/og-caseitalia.jpg'));
    setM('name', 'twitter:card', 'summary_large_image');
    const ld = tag('script[type="application/ld+json"]', () => { const s = document.createElement('script'); s.type = 'application/ld+json'; return s; });
    ld.textContent = m.ld ? JSON.stringify({ '@context': 'https://schema.org', '@graph': m.ld }) : '';
  };

  // link interni: da #pagina a /pagina/ (anche per quelli creati dopo)
  const fixA = (a) => { const raw = a.getAttribute('href'); if (!raw || raw[0] !== '#' || raw.length < 2) return; const h = raw.slice(1), p = keyPath(h); if (p) a.setAttribute('href', p); else if (homeAnchor(h)) a.setAttribute('href', '/#' + h); };
  const fixLinks = (n) => { if (n.nodeType !== 1) return; if (n.matches('a[href^="#"]')) fixA(n); n.querySelectorAll('a[href^="#"]').forEach(fixA); };
  new MutationObserver((ms) => ms.forEach((m) => m.addedNodes.forEach(fixLinks))).observe(document.body, { childList: true, subtree: true });

  let lastPath = location.pathname;
  const nav = (h, push = true) => {
    h = ALIAS[h] || h;
    const url = keyPath(h) || (homeAnchor(h) ? '/#' + h : '/');
    if (push && url !== location.pathname + location.hash) history.pushState(null, '', url);
    lastPath = location.pathname;
    onHash(h === 'home' ? '' : h); setMeta(h === 'home' ? '' : h);
  };
  document.addEventListener('click', (e) => {
    if (e.defaultPrevented || e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    const a = e.target.closest('a[href]'); if (!a || (a.target && a.target !== '_self') || a.hasAttribute('download')) return;
    const raw = a.getAttribute('href');
    let h;
    if (raw[0] === '#') { h = raw.slice(1); if (!(keyPath(h) || homeAnchor(h))) return; }
    else { const u = new URL(raw, location.href); if (u.origin !== location.origin || /\.\w{2,5}$/.test(u.pathname)) return; const k = pathKey(u.pathname); h = k === 'home' ? decodeURIComponent(u.hash.slice(1)) : k; }
    e.preventDefault(); nav(h);
  });
  addEventListener('popstate', () => { if (location.pathname === lastPath && pathKey(location.pathname) !== 'home') return; lastPath = location.pathname; const h = curKey(); onHash(h); setMeta(h); });

  // pagine legali
  const LEGAL = __LEGAL__;
  const drawLegal = (k) => { const [t, body] = LEGAL[k]; $('legt').textContent = t; $('legc').textContent = t; $('legbody').innerHTML = body; };
