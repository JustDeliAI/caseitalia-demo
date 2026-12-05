# Testi delle pagine legali del sito definitivo.
# BOZZA: i dati del titolare vengono dall'informativa attuale di caseitaliagroup.com.
# Prima di andare online li deve approvare il titolare (o il suo consulente privacy).

TITOLARE = ("CASEITALIA di Alessandro Spano, sede legale in Corso Torino 79, Buttigliera Alta (TO), "
            "P.IVA 11129840010, email <a href=\"mailto:sede.caseitalia@gmail.com\">sede.caseitalia@gmail.com</a>")

DIRITTI = """<h2>I tuoi diritti</h2>
<p>In ogni momento puoi chiedere di accedere ai tuoi dati, correggerli, cancellarli, limitarne il trattamento, opporti al trattamento e riceverli in un formato leggibile (articoli 15-22 del GDPR). Puoi anche ritirare il consenso che hai dato, senza che questo tocchi quanto fatto prima. Basta scrivere a <a href="mailto:sede.caseitalia@gmail.com">sede.caseitalia@gmail.com</a>.</p>
<p>Se pensi che i tuoi dati siano trattati in modo non corretto puoi fare reclamo al Garante per la protezione dei dati personali (<a href="https://www.garanteprivacy.it" target="_blank" rel="noopener">garanteprivacy.it</a>).</p>"""

PRIVACY = f"""<p class="lead">Questa pagina spiega quali dati raccoglie il sito di Caseitalia, perché e per quanto tempo, come chiede il Regolamento UE 2016/679 (GDPR).</p>
<h2>Chi è il titolare del trattamento</h2>
<p>{TITOLARE}.</p>
<h2>Quali dati raccogliamo</h2>
<p><b>Dati che ci dai tu.</b> Quando compili un modulo (richiesta di visita, contatti, lascia una richiesta, vendi immobile) ci mandi nome, cognome, telefono, email se la scrivi, e le informazioni sull'immobile che cerchi o che vuoi vendere. Se ci scrivi su WhatsApp, il messaggio passa da WhatsApp con le sue regole sulla privacy.</p>
<p><b>Dati di navigazione.</b> Come ogni sito, il server registra per motivi tecnici e di sicurezza alcune informazioni come l'indirizzo IP, il browser e l'orario delle richieste. Non le usiamo per profilarti.</p>
<p><b>Posizione.</b> Solo se usi "Cerca intorno a te" e dai il permesso nel browser, la tua posizione serve a mostrarti le case vicine. Resta nel tuo browser: non la salviamo e non ci arriva.</p>
<p><b>Case salvate.</b> Le case che salvi con il cuore restano solo nel tuo browser, su questo dispositivo.</p>
<h2>Perché li usiamo</h2>
<p>1. Per rispondere alla tua richiesta e darti il servizio che chiedi (visita, informazioni, valutazione, vendita o affitto): la base giuridica è l'esecuzione di misure precontrattuali su tua richiesta (art. 6.1.b GDPR).</p>
<p>2. Per mandarti comunicazioni commerciali sui nostri immobili e servizi, solo se ci dai il consenso spuntando la casella apposita (art. 6.1.a GDPR). Il consenso è facoltativo e puoi ritirarlo quando vuoi.</p>
<h2>Chi tratta i dati per nostro conto</h2>
<p>Usiamo alcuni fornitori che trattano i dati solo per farci funzionare il sito: il servizio di hosting del sito, il servizio che ci recapita per email i moduli compilati, e OpenStreetMap, da cui il browser carica le immagini delle mappe. I dati non sono venduti né ceduti a terzi per loro scopi. Alcuni di questi fornitori possono trattare dati fuori dall'Unione europea: in quel caso il trasferimento avviene con le garanzie previste dal GDPR.</p>
<h2>Per quanto tempo li teniamo</h2>
<p>I dati delle richieste li teniamo per il tempo necessario a gestirle e per gli obblighi di legge. Quelli per le comunicazioni commerciali non oltre 24 mesi dal consenso.</p>
<h2>Minori</h2>
<p>Il sito non è rivolto ai minori. Se ci arrivano dati di un minore, li cancelliamo appena ce ne accorgiamo o su richiesta.</p>
{DIRITTI}"""

PRIVACY_CV = f"""<p class="lead">Questa informativa riguarda chi si candida a lavorare con Caseitalia dalla pagina "Entra nel gruppo".</p>
<h2>Chi è il titolare del trattamento</h2>
<p>{TITOLARE}.</p>
<h2>Quali dati raccogliamo</h2>
<p>I dati che scrivi nel modulo (dati anagrafici, contatti, titolo di studio, occupazione, esperienze) e il curriculum che alleghi. Ti chiediamo di non inserire nel curriculum dati non necessari, come quelli sulla salute, se non servono per la selezione.</p>
<h2>Perché li usiamo</h2>
<p>Solo per valutare la tua candidatura e contattarti per un colloquio. La base giuridica sono le misure precontrattuali che chiedi inviando la candidatura (art. 6.1.b GDPR) e, per i curriculum inviati spontaneamente, quanto previsto dall'art. 111-bis del Codice privacy.</p>
<h2>Chi li vede</h2>
<p>Il titolare e le persone di Caseitalia che si occupano della selezione. Il modulo e il curriculum ci arrivano tramite un servizio esterno di invio moduli, che li tratta solo per nostro conto.</p>
<h2>Per quanto tempo li teniamo</h2>
<p>Per il tempo della selezione e al massimo 24 mesi, per poterti ricontattare per altre posizioni, salvo che tu ci chieda prima di cancellarli.</p>
{DIRITTI}"""

COOKIE = f"""<p class="lead">Il sito di Caseitalia non usa cookie di profilazione, di pubblicità o di statistica. Per questo non ti chiediamo di accettare niente quando entri.</p>
<h2>Cosa usa il sito</h2>
<p><b>Memoria del browser per le case salvate.</b> Quando salvi una casa con il cuore, l'elenco resta nella memoria del tuo browser (localStorage) per ritrovarlo quando torni. È uno strumento tecnico che serve a una funzione che chiedi tu, non viene letto da nessun altro e puoi cancellarlo svuotando i dati di navigazione.</p>
<p><b>Mappe.</b> Le mappe vengono da OpenStreetMap: per mostrarle il tuo browser scarica le immagini dai loro server, che vedono il tuo indirizzo IP come per qualsiasi sito. OpenStreetMap non mette cookie.</p>
<p><b>Link esterni.</b> Google Maps, Street View, WhatsApp e la pagina di valutazione online si aprono solo se li tocchi, in una nuova scheda, con le regole sui cookie dei rispettivi siti.</p>
<h2>Titolare</h2>
<p>{TITOLARE}. Per ogni domanda leggi la <a href="/privacy/">privacy policy</a> o scrivici.</p>"""

LEGAL = {
    "privacy": ["Privacy policy", PRIVACY],
    "privacy-candidature": ["Privacy candidature", PRIVACY_CV],
    "cookie": ["Cookie policy", COOKIE],
}
