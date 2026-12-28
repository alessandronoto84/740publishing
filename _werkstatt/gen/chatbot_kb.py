# Wissensbasis für den Chat-Assistenten (chatbot.js) aus den fertigen Seiten erzeugen.
# Aufruf nach build.py, pages.py und english.py:  python3 gen/chatbot_kb.py $S
# Liest nur, was auf der Webseite steht (Buchseiten, Startseite, Ghostwriting-Seite, English Editions, Impressum),
# und schreibt $S/site/chatbot-wissen.js (setzt window.ChatbotWissen).
import glob, html, json, os, re, sys

S = sys.argv[1]
SITE = f'{S}/site'


def txt(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    return html.unescape(re.sub(r'\s+', ' ', s)).strip()


def one(pat, s, flags=re.S):
    m = re.search(pat, s, flags)
    return txt(m.group(1)) if m else ''


# ---------- Bücher aus den Buchseiten ----------
books = []
for f in sorted(glob.glob(f'{SITE}/buch/*.html')):
    s = open(f, encoding='utf-8').read()
    if 'name="robots" content="noindex"' in s: continue   # nicht mehr erhältliche Bücher nicht empfehlen
    info = s[s.find('<article class="bp">'):s.find('</article>')]
    cr = re.search(r'<nav class="crumbs".*?</nav>', s, re.S)
    crumbs = re.findall(r'<a href="[^"]*">([^<]+)</a>', cr.group(0) if cr else '')
    cat = html.unescape(crumbs[1]) if len(crumbs) > 1 else ''
    fmts, shops = [], []
    for fm, shop in re.findall(r'<a class="buy(?: own)?"[^>]*><span class="fmt">([^<]+)</span><span class="shop">([^<]+)</span></a>', info):
        fm = re.sub(r'\s*·\s*', ' ', html.unescape(fm).replace('\xa0', ' ')).strip()   # „E-Book · 4,99 €“ -> „E-Book 4,99 €“
        name = re.sub(r' [\d.,]+ €$', '', fm)
        gleich = [x for x in fmts if re.sub(r' [\d.,]+ €$', '', x) == name]
        if not gleich:
            fmts.append(fm)
        elif fm != name and gleich[0] == name:   # Eintrag mit Preis geht dem ohne Preis vor
            fmts[fmts.index(name)] = fm
        sh = re.sub(r'^bei | kaufen$', '', html.unescape(shop))
        if sh not in shops:
            shops.append(sh)
    pend = [txt(x).replace('bald verfügbar', '').strip() for x in re.findall(r'<span class="fb bald"[^>]*>(.*?)</small></span>', info)]
    b = {
        't': one(r'<h1>(.*?)</h1>', info),
        'sub': one(r'<p class="bp-kw">(.*?)</p>', info),
        'a': re.sub(r'^von ', '', one(r'<p class="bp-author">(.*?)</p>', info)),
        'g': one(r'<p class="eyebrow">(.*?)</p>', info),
        'c': cat,
        'd': one(r'<p class="bp-blurb">(.*?)</p>', info),
        'f': fmts + [f'{p} (bald verfügbar)' for p in pend if p not in fmts],
        'shops': shops,
        'u': 'buch/' + os.path.basename(f),
    }
    ser = one(r'<p class="bp-series">(.*?)</p>', info)
    if ser:
        b['r'] = ser.replace('Reihe: ', '')
    if b['t']:
        books.append(b)

# ---------- Startseite ----------
idx = open(f'{SITE}/index.html', encoding='utf-8').read()
neu_sec = re.search(r'<section class="sec wrap" id="neu"[^>]*>(.*?)</section>', idx, re.S)
neu_titles = [txt(t) for t in re.findall(r'<article class="nb">.*?<h3><a [^>]*>(.*?)</a></h3>', neu_sec.group(1) if neu_sec else '', re.S)]
by_title = {b['t']: b for b in books}
neu_urls = [by_title[t]['u'] for t in neu_titles if t in by_title]
series = [(txt(n), txt(d)) for n, d in re.findall(r'<div class="series"><div class="shead"><h3>(.*?)</h3><p>(.*?)</p>', idx, re.S)]
about_p = [txt(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', re.search(r'<section class="sec wrap about" id="verlag">(.*?)</section>', idx, re.S).group(1), re.S)]
about_p = [p for p in about_p if len(p) > 60]
# Satz zu den Formaten aus „Über uns“; fehlt er, bleibt avail leer und die Antworten beginnen ohne ihn
avail = next((x.strip() for p in about_p for x in re.split(r'(?<=\.)\s', p) if 'Taschenbuch' in x and 'E-Book' in x), '')
_m = re.search(r'mailto:([\w.+-]+@[\w-]+\.[a-z]+)', idx)
mail = _m.group(1) if _m else ''
social = []
for u, lab in [('instagram.com', 'Instagram'), ('tiktok.com', 'TikTok'), ('linktr.ee', 'Linktree')]:
    m = re.search(r'href="(https://[^"]*' + re.escape(u) + r'[^"]*)"', idx)
    if m:
        social.append({'t': lab, 'h': m.group(1)})
addr = re.sub(r'^740 Publishing\s*·\s*', '', one(r'<address>(.*?)<br>', idx)).strip(' ·')

# ---------- Impressum ----------
imp = txt(open(f'{SITE}/impressum.html', encoding='utf-8').read().split('<main', 1)[-1].split('</main>')[0])
_o = re.search(r'Inhaber: (.+?) Burgstraße', imp)
owner = _o.group(1) if _o else ''

# ---------- Versand, Zahlung, Widerruf aus AGB und Widerrufsbelehrung ----------
# Ändert sich eine dieser Angaben, bricht der Lauf hier ab, statt eine veraltete Auskunft zu schreiben.
agb = txt(open(f'{SITE}/shop-agb.html', encoding='utf-8').read())
wid = txt(open(f'{SITE}/widerruf.html', encoding='utf-8').read())
def aus(quelle, pat, was):
    m = re.search(pat, quelle)
    if not m: sys.exit(f'chatbot_kb: Angabe „{was}“ nicht mehr gefunden. Antwort im Chatbot prüfen und Muster anpassen.')
    return m.group(1) if m.groups() else m.group(0)
aus(agb, r'Gedruckte Bücher liefern wir derzeit versandkostenfrei', 'versandkostenfrei')
aus(agb, r'E-Books liefern wir ohne Versandkosten', 'E-Books ohne Versandkosten')
aus(agb, r'Rabatte oder Gutscheine auf preisgebundene Bücher bieten wir nicht an', 'keine Rabatte')
aus(agb, r'für jede Bestellung einzeln gedruckt', 'Druck auf Bestellung')
aus(agb, r'Kommt ein Buch nicht oder beschädigt an, melden Sie sich bitte bei uns; wir sorgen für Ersatz', 'Ersatz')
aus(agb, r'E-Books erlischt das Widerrufsrecht vorzeitig', 'Widerruf E-Book')
aus(agb, r'tragen Sie die unmittelbaren Kosten der Rücksendung', 'Rücksendekosten')
aus(wid, r'binnen vierzehn Tagen', 'Widerrufsfrist')
land = aus(agb, r'Wir liefern nur an Adressen in ([^.]+)\.', 'Lieferländer')
zeit = aus(agb, r'Die Lieferzeit beträgt (etwa [^.]+?) ab Zahlungseingang', 'Lieferzeit')
zahl = aus(agb, r'Wir akzeptieren ([^.]+)\.', 'Zahlungsarten')
link_tage, link_mal = re.search(r'Der Link ist (\d+) Tage gültig und erlaubt höchstens (\d+) Downloads', agb).groups() \
    if re.search(r'Der Link ist \d+ Tage gültig und erlaubt höchstens \d+ Downloads', agb) else sys.exit('chatbot_kb: Angabe „Download-Link“ fehlt')
ab = {}
for b in books:
    for f in b['f']:
        m = re.match(r'(E-Book|Taschenbuch|Hardcover) ([\d.]+,\d\d) €$', f)
        if m: ab[m.group(1)] = min(ab.get(m.group(1), 1e9), float(m.group(2).replace('.', '').replace(',', '.')))
if len(ab) != 3: sys.exit('chatbot_kb: Preise auf den Buchseiten nicht gefunden')
euro = lambda x: f'{x:.2f}'.replace('.', ',') + '\xa0€'

# ---------- English Editions ----------
en = open(f'{SITE}/en/index.html', encoding='utf-8').read()
en_main = en[en.find('<main'):]
en_titles = [txt(t) for t in re.findall(r'<article class="mini enbook"[^>]*>.*?<h3[^>]*>(.*?)</h3>', en_main, re.S)]
en_gp = len(re.findall(r'<a class="buy sm" href="https://play\.google\.com/', en_main))
en_count = len(en_titles)

# ---------- Kategorien ----------
cats = [html.unescape(c) for c in re.findall(r'<section class="catsec" data-cat="([^"]+)">', idx)]
for b in books:
    if b['c'] and b['c'] not in cats:
        cats.append(b['c'])
count = {c: sum(1 for b in books if b['c'] == c) for c in cats}
KAT_KW = {
    'Romane': ['roman', 'romane', 'belletristik', 'geschichten', 'fiction'],
    'Sachbuch & Ratgeber': ['sachbuch', 'sachbuecher', 'ratgeber', 'sachbuechern'],
    'Reiseführer': ['reisefuehrer', 'reisebuch', 'reisebuecher', 'reisen', 'reise'],
}
kategorien = {c: {'c': c, 'k': KAT_KW.get(c, [c.lower()])} for c in cats}
authors = []
for b in books:
    if b['a'] not in authors:
        authors.append(b['a'])

contact_links = ([{'t': 'E-Mail schreiben', 'h': f'mailto:{mail}'}] if mail else []) + [{'t': 'Impressum', 'h': 'impressum.html'}]

faq = []
def F(id, q, a, k, links=None, nxt=None, b=None):
    e = {'id': id, 'q': q, 'a': a, 'k': k}
    if links: e['links'] = links
    if nxt: e['next'] = nxt
    if b: e['b'] = b
    faq.append(e)

F('programm', 'Welche Bücher gibt es?',
  f'Im Programm sind {len(books)} Titel:\n' + '\n'.join(f'- {c}: {count[c]}' for c in cats) +
  '\nFrag mich nach einem Titel, einer Autorin, einem Autor oder einem Thema, zum Beispiel „Bücher über Kaffee“ oder „Reiseführer Japan“.',
  ['welche bücher', 'bücher', 'buch', 'programm', 'katalog', 'sortiment', 'alle bücher', 'titel', 'angebot', 'gesamtkatalog', 'übersicht', 'liste'],
  [{'t': 'Gesamtkatalog', 'h': 'index.html#katalog'}], cats + ['Neuerscheinungen'])
if neu_urls:
    F('neu', 'Was ist neu?', 'Das sind die neuesten Bücher und Ausgaben:',
      ['neu', 'neuerscheinung', 'neuerscheinungen', 'neuheiten', 'aktuell', 'neuste', 'neueste', 'rampenlicht', 'trailer'],
      [{'t': 'Neuerscheinungen ansehen', 'h': 'index.html#neu'}], ['Wie bestelle ich?', 'Welche Bücher gibt es?'], neu_urls[:4])
if series:
    F('reihen', 'Welche Reihen gibt es?', 'Diese Reihen gibt es bei 740 Publishing:\n' + '\n'.join(f'- {n}: {d}' for n, d in series),
      ['reihe', 'reihen', 'serie', 'serien', 'band', 'baende', 'fortsetzung', 'teil'],
      [{'t': 'Unsere Reihen', 'h': 'index.html#reihen'}], ['Reiseführer', 'Welche Bücher gibt es?'])
vor = avail + '\n' if avail else ''
F('versand', 'Was kostet der Versand?',
  f'Der Versand ist derzeit kostenlos. Gedruckte Bücher liefern wir nur nach {land}. Jedes Buch wird für dich einzeln gedruckt und direkt verschickt. Die Lieferzeit beträgt {zeit} ab Zahlungseingang.' +
  '\nE-Books bekommst du ohne Versandkosten gleich nach der Zahlung als Download.' +
  f'\nKommt ein Buch nicht oder beschädigt an, melde dich bitte bei uns: {mail}. Wir sorgen für Ersatz.',
  ['versand', 'versandkosten', 'versandkostenfrei', 'porto', 'lieferung', 'lieferzeit', 'lieferkosten', 'liefern', 'liefert', 'zustellung', 'verschicken', 'verschickt', 'paket verfolgen', 'sendung',
   'österreich', 'schweiz', 'beschädigt', 'wie lange dauert die lieferung', 'was kostet der versand', 'kostet versand', 'kostenloser versand', 'wann kommt mein buch'],
  [{'t': 'AGB: Lieferung', 'h': 'shop-agb.html'}], ['Wie bestelle ich?', 'Wie kann ich bezahlen?', 'Kann ich widerrufen?'])
F('bestellen', 'Wie bestelle ich?',
  vor + 'Auf jeder Buchseite stehen die Kauf-Buttons mit Format und Preis. „Direkt vom Verlag“ führt auf unsere Bezahlseite.' +
  '\nE-Books bekommst du nach der Zahlung sofort als EPUB zum Herunterladen, ohne Kopierschutz, dazu den Link per E-Mail. Gedruckte Bücher schicken wir dir versandkostenfrei nach Hause.' +
  '\nEinzelne Buttons führen zu anderen Shops, zum Beispiel Google Play. Steht bei einem Format „bald verfügbar“, ist es noch nicht erhältlich.',
  ['bestellen', 'bestellung', 'kaufen', 'kauf', 'erhältlich', 'bekommen', 'kriegen', 'epubli', 'amazon', 'buchhandel', 'buchhandlung', 'hugendubel', 'shop', 'isbn', 'wo kaufen', 'wie bestelle'],
  [{'t': 'Zum Katalog', 'h': 'index.html#katalog'}], ['Was kostet der Versand?', 'Wie kann ich bezahlen?', 'Was kostet ein Buch?'])
F('zahlung', 'Wie kann ich bezahlen?',
  f'Mit {zahl}. Welche Zahlungsarten dir angeboten werden, siehst du auf der Bezahlseite. Das kann je nach Gerät, Land und Betrag abweichen.',
  ['bezahlen', 'zahlen', 'zahlung', 'zahlungsart', 'zahlungsarten', 'zahlungsmethoden', 'paypal', 'kreditkarte', 'karte', 'klarna', 'rechnung', 'apple pay', 'google pay', 'amazon pay', 'überweisung', 'lastschrift'],
  [{'t': 'AGB: Zahlung', 'h': 'shop-agb.html'}], ['Was kostet der Versand?', 'Wie bestelle ich?'])
F('widerruf', 'Kann ich widerrufen?',
  'Gedruckte Bücher: Du kannst den Kauf innerhalb von vierzehn Tagen nach Erhalt ohne Angabe von Gründen widerrufen. Die unmittelbaren Kosten der Rücksendung trägst du.' +
  '\nE-Books: Beim Kauf stimmst du zu, dass wir den Download sofort bereitstellen. Damit erlischt das Widerrufsrecht.' +
  '\nMaßgeblich ist die Widerrufsbelehrung. Dort steht auch, wie der Widerruf geht.',
  ['widerruf', 'widerrufen', 'widerrufsrecht', 'rückgabe', 'zurückgeben', 'zurückschicken', 'zurücksenden', 'rücksendung', 'retoure', 'umtausch', 'umtauschen', 'stornieren', 'storno', 'geld zurück', 'erstattung', 'kündigen',
   'buch zurückgeben', 'buch zurückschicken', 'buch zurücksenden', 'bücher zurückgeben', 'ich zurückgeben', 'ich zurückschicken'],
  [{'t': 'Widerrufsbelehrung', 'h': 'widerruf.html'}, {'t': 'Vertrag widerrufen', 'h': 'https://shop.740publishing.de/widerrufen'}], ['Kontakt', 'Was kostet der Versand?'])
F('download', 'Wie bekomme ich mein E-Book?',
  f'Nach der Zahlung erscheint der Download auf der Bestätigungsseite, und du bekommst den Link per E-Mail. Er gilt {link_tage} Tage und erlaubt höchstens {link_mal} Downloads. Danach schicken wir dir auf Anfrage an {mail} kostenlos einen neuen.' +
  '\nDas E-Book ist eine EPUB-Datei ohne Kopierschutz. Auf dem Kindle liest du sie über „Send to Kindle“ von Amazon.',
  ['download', 'downloads', 'herunterladen', 'runterladen', 'link abgelaufen', 'downloadlink', 'kindle', 'epub', 'tolino', 'ereader', 'e reader', 'öffnen', 'kopierschutz', 'drm'],
  None, ['Wie bestelle ich?', 'Kontakt'])
F('formate', 'Gibt es E-Books und gedruckte Bücher?',
  vor + 'Welche Formate es für ein bestimmtes Buch gibt (E-Book, Taschenbuch, Hardcover), steht auf der jeweiligen Buchseite. Nenn mir einfach den Titel.',
  ['ebook', 'ebooks', 'e book', 'e books', 'taschenbuch', 'taschenbücher', 'hardcover', 'gebunden', 'print', 'gedruckt', 'format', 'formate', 'digital', 'softcover'],
  None, ['Was kostet ein Buch?', 'Wie bestelle ich?', 'Welche Bücher gibt es?'])
F('preis', 'Was kostet ein Buch?',
  f'Direkt bei uns gibt es E-Books ab {euro(ab["E-Book"])}, Taschenbücher ab {euro(ab["Taschenbuch"])} und Hardcover ab {euro(ab["Hardcover"])}. Der Versand gedruckter Bücher ist derzeit kostenlos.' +
  '\nDen genauen Preis findest du auf der Buchseite. Nenn mir einen Titel, dann zeige ich ihn dir. Wegen der Buchpreisbindung bieten wir keine Rabatte oder Gutscheine an.',
  ['preis', 'preise', 'kosten', 'kostet', 'euro', 'teuer', 'guenstig', 'billig', 'rabatt', 'gutschein', 'was kostet ein buch', 'was kosten die bücher'],
  None, ['Was kostet der Versand?', 'Wie bestelle ich?'])
if en_count:
    F('englisch', 'Gibt es englische Ausgaben?',
      f'Ja. {en_count} ausgewählte Titel gibt es als „English Editions“ übersetzt ins Englische, als E-Book. ' +
      f'Du kannst sie direkt beim Verlag kaufen und gleich nach der Zahlung herunterladen. {en_gp} davon gibt es auch bei Google Play Books.' +
      '\nAusgaben: ' + ', '.join(en_titles) + '.',
      ['englisch', 'english', 'englische', 'englischer', 'übersetzung', 'übersetzt', 'translation', 'google play', 'play books', 'ausland', 'in english', 'edition', 'editions'],
      [{'t': 'English Editions', 'h': 'en/'}], ['Welche Bücher gibt es?', 'Kontakt'])
# ---------- Ghostwriting-Seite (handgepflegt: buch-schreiben-lassen/index.html) ----------
GW = 'buch-schreiben-lassen/'
_gwf = f'{SITE}/buch-schreiben-lassen/index.html'
if os.path.exists(_gwf):
    gw = open(_gwf, encoding='utf-8').read()
    gw_main = gw[gw.find('<main'):gw.find('</main>')]
    packs = []
    for art in re.split(r'<(?:article|div) class="pack(?:\s[^"]*)?"', gw_main)[1:]:
        h = re.search(r'<h3[^>]*>(.*?)</h3>', art, re.S)
        name = txt(re.sub(r'<small>.*?</small>', '', h.group(1), flags=re.S)) if h else ''
        price = one(r'<p class="price">(.*?)</p>', art)
        scope = one(r'<p class="scope">(.*?)</p>', art)
        if name and price:
            packs.append(f'- {name}: {price}' + (f' ({scope})' if scope else ''))
    gw_lead = one(r'<p class="lead">(.*?)</p>', gw_main)
    gw_ans = '740 Publishing schreibt dein Buch für dich: Biografien und Autobiografien, Sachbücher und Ratgeber sowie Romane. ' \
        'Du erzählst im KI-Interview, wir übernehmen Konzept, Ghostwriting, Lektorat, Cover, Satz und Veröffentlichung. Dafür verwenden wir die Werkzeuge von Libravo (libravo.de).' \
        + (('\n' + gw_lead) if gw_lead and gw_lead not in ('',) else '')
    F('ghostwriting', 'Kann ich mein Buch schreiben lassen?', gw_ans,
      ['buch schreiben lassen', 'schreiben lassen', 'ghostwriting', 'ghostwriter', 'biografie', 'autobiografie', 'memoiren', 'lebensgeschichte', 'familiengeschichte',
       'eigenes buch', 'mein buch', 'buch veröffentlichen', 'veröffentlichen', 'roman schreiben', 'sachbuch schreiben', 'ratgeber schreiben', 'interview', 'libravo', 'bookarchitect', 'buchidee'],
      [{'t': 'Buch schreiben lassen', 'h': GW}, {'t': 'Projekt anfragen', 'h': GW + '#anfrage'}], ['Was kosten die Pakete?', 'Kontakt'])
    if packs:
        F('pakete', 'Was kosten die Pakete?',
          'Es gibt drei Komplettpakete bis zur Veröffentlichung, jeweils mit zehn gedruckten Exemplaren:\n' + '\n'.join(packs) +
          '\nDer genaue Preis richtet sich nach Umfang und Aufwand und wird nach dem Erstgespräch individuell angeboten. Eine Anfrage ist unverbindlich.',
          ['paket', 'pakete', 'start', 'classic', 'premium', 'ghostwriting preis', 'ghostwriting kosten', 'was kostet ghostwriting', 'buch schreiben lassen kosten',
           'kosten buch schreiben', 'preis ghostwriter', 'exemplare', 'zehn exemplare', 'freiexemplare'],
          [{'t': 'Pakete ansehen', 'h': GW + '#pakete'}, {'t': 'Projekt anfragen', 'h': GW + '#anfrage'}], ['Kann ich mein Buch schreiben lassen?', 'Kontakt'])
    for i, (q, a) in enumerate(re.findall(r'<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>', gw_main, re.S)):
        q, a = txt(q), txt(a)
        if q and a:
            kw = [w for w in re.findall(r'[a-zäöüß]{5,}', q.lower()) if w not in ('kann', 'wird', 'werden', 'meine', 'meinen', 'einen', 'einem', 'eines', 'dieser', 'diese', 'welche', 'wieviel', 'gibt')]
            F(f'gw{i+1}', q, a, kw[:6], [{'t': 'Buch schreiben lassen', 'h': GW + '#faq'}], ['Was kosten die Pakete?', 'Kontakt'])

F('kontakt', 'Wie erreiche ich den Verlag?',
  f'740 Publishing\n{addr}\nE-Mail: {mail}' + ('\nAuf Social Media: ' + ', '.join(s["t"] for s in social) + '.' if social else ''),
  ['kontakt', 'kontaktieren', 'erreichen', 'email', 'e mail', 'mail', 'adresse', 'anschrift', 'schreiben', 'nachricht', 'frage', 'anfrage', 'ansprechpartner', 'telefon', 'anrufen', 'instagram', 'tiktok', 'linktree', 'social media'],
  contact_links + social, ['Impressum', 'Rezensionsexemplar'])
F('impressum', 'Impressum', 'Das Impressum mit allen Pflichtangaben findest du hier. Inhaber von 740 Publishing ist ' + (owner or 'Alessandro Noto') + ', ' + addr + '.',
  ['impressum', 'inhaber', 'verantwortlich', 'betreiber', 'rechtliches', 'datenschutz', 'datenschutzerklärung'],
  [{'t': 'Impressum', 'h': 'impressum.html'}, {'t': 'Datenschutz', 'h': 'datenschutz.html'}], ['Kontakt'])
F('presse', 'Gibt es Rezensionsexemplare?',
  'Ja. Wer über Bücher schreibt, einen Buchblog oder einen Bookstagram- oder BookTok-Kanal betreibt, kann Rezensionsexemplare als E-Book oder Print anfragen, per E-Mail an ' + mail + '.',
  ['presse', 'rezension', 'rezensionsexemplar', 'rezensionsexemplare', 'blogger', 'blog', 'bookstagram', 'booktok', 'leseexemplar', 'influencer', 'kooperation'],
  [{'t': 'Exemplar anfragen', 'h': f'mailto:{mail}?subject=Anfrage%20Rezensionsexemplar'}, {'t': 'Presse & Blogger', 'h': 'index.html#presse'}], ['Kontakt'])
F('verlag', 'Wer ist 740 Publishing?', '\n'.join(about_p[:2]),
  ['verlag', 'ueber euch', 'wer seid', 'wer ist', 'über uns', 'lingen', 'unabhängig', 'verleger', 'hintergrund', 'firma', '740'],
  [{'t': 'Über den Verlag', 'h': 'index.html#verlag'}], ['Welche Bücher gibt es?', 'Kontakt'])
F('autoren', 'Welche Autorinnen und Autoren gibt es?',
  'Bei 740 Publishing erscheinen Bücher von: ' + ', '.join(authors) + '. Laut Impressum erscheinen die Bücher teilweise unter Pseudonymen.\nNenn mir einen Namen, dann zeige ich dir die Bücher.',
  ['autor', 'autoren', 'autorin', 'autorinnen', 'schriftsteller', 'pseudonym', 'pseudonyme', 'wer schreibt', 'geschrieben'],
  None, authors[:4])
F('bot', 'Speichert der Assistent meine Eingaben?',
  'Ich bin ein automatischer Assistent. Ich laufe nur in deinem Browser, nutze keine Cookies und speichere oder versende deine Eingaben nicht. Ich antworte ausschließlich mit Informationen von dieser Webseite und bin keine Beratung.',
  ['speichern', 'speicherst', 'speichert', 'gespeichert', 'cookies', 'datenschutz assistent', 'bot', 'chatbot', 'ki', 'künstliche intelligenz', 'mensch', 'wer bist du', 'roboter'],
  None, ['Welche Bücher gibt es?', 'Kontakt'])
F('danke', 'Danke', 'Gern! Wenn du noch etwas wissen möchtest, frag einfach.',
  ['danke', 'dankeschön', 'super', 'toll', 'perfekt', 'tschüss', 'ciao', 'bye'], None, None)

kb = {
    'titel': '740 Publishing · Assistent',
    'begruessung': 'Hallo! Ich bin der automatische Assistent von 740 Publishing. Frag mich nach Büchern, Autorinnen und Autoren, Themen, Bestellung oder Kontakt.',
    'vorschlaege': ['Welche Bücher gibt es?', 'Wie bestelle ich?', 'Was kostet der Versand?', 'Kann ich mein Buch schreiben lassen?', 'Kontakt'],
    'nachBuch': ['Wie bestelle ich?', 'Welche Bücher gibt es?', 'Kontakt'],
    'fallback': {
        'a': 'Dazu habe ich auf dieser Webseite leider nichts gefunden. Versuch es mit einem Buchtitel, einem Namen oder einem Thema, oder schreib dem Verlag direkt: ' + mail,
        'links': contact_links,
        'next': ['Welche Bücher gibt es?', 'Wie bestelle ich?', 'Kontakt'],
    },
    'katalog': {'t': 'Gesamtkatalog', 'h': 'index.html#katalog'},
    'kategorien': kategorien,
    'faq': faq,
    'buecher': books,
}
# ---------- Englische Wissensbasis (aus en/index.html) ----------
en_books = []
for sec_id, sec_name, body in re.findall(r'<section class="catsec" id="kat-([\w-]+)"[^>]*><h2 class="sech"[^>]*>(.*?) <span>.*?</h2>(.*?)</section>', en_main, re.S):
    for aid, art in re.findall(r'<article class="mini enbook" id="([\w-]+)">(.*?)</article>', body, re.S):
        pr = re.search(r'<p class="ab">(.*?)</p>', art)
        en_books.append({
            't': one(r'<h3[^>]*>(.*?)</h3>', art), 'sub': one(r'<p class="ensub">(.*?)</p>', art), 'a': one(r'<p class="author">(.*?)</p>', art),
            'g': txt(sec_name), 'c': txt(sec_name), 'd': one(r'<p class="mblurb">(.*?)</p>', art),
            'f': ['E-book' + (f' {pr.group(1)}' if pr else '')], 'u': f'en/#{aid}',
        })
en_lead = one(r'<p class="enlead">(.*?)</p>', en_main)
en_cats = []
for b in en_books:
    if b['c'] not in en_cats:
        en_cats.append(b['c'])
en_count_c = {c: sum(1 for b in en_books if b['c'] == c) for c in en_cats}
en_addr = one(r'<address>(.*?)<br>', en).replace('740 Publishing · ', '')
en_authors = []
for b in en_books:
    if b['a'] not in en_authors:
        en_authors.append(b['a'])
EN_KAT = {'Travel Guides': ['travel', 'travel guide', 'travel guides', 'countries', 'trip', 'vacation', 'holiday'], 'Novels': ['novel', 'novels', 'fiction', 'story', 'stories', 'romance'],
          'Thrillers & Mysteries': ['thriller', 'thrillers', 'mystery', 'mysteries', 'crime', 'suspense'], 'Fantasy & Science Fiction': ['fantasy', 'adventure', 'science fiction', 'sci fi'], 'Handbooks': ['handbook', 'handbooks', 'reference', 'guide', 'guides'],
          'Psychology & Life': ['psychology', 'self help', 'relationships', 'nonfiction', 'non fiction'], 'Spirituality': ['spirituality', 'spiritual', 'esoteric'],
          'Fitness & Body': ['fitness', 'training', 'workout', 'body'], 'Society & Culture': ['society', 'culture', 'politics'], 'Food & Drink': ['food', 'drink', 'food and drink']}
en_contact = [{'t': 'Send email', 'h': f'mailto:{mail}'}, {'t': 'Legal notice', 'h': 'en/legal-notice.html'}]
en_faq = []
def E(id, q, a, k, links=None, nxt=None, b=None):
    e = {'id': id, 'q': q, 'a': a, 'k': k}
    if links: e['links'] = links
    if nxt: e['next'] = nxt
    if b: e['b'] = b
    en_faq.append(e)
E('books', 'Which books are available in English?',
  f'There are {len(en_books)} English editions:\n' + '\n'.join(f'- {c}: {en_count_c[c]}' for c in en_cats) + '\nAsk me about a title, an author or a topic, e.g. “artificial intelligence” or “Konstanze Frey”.',
  ['books', 'book', 'english books', 'titles', 'catalogue', 'catalog', 'list', 'all books', 'english editions', 'editions', 'available', 'program'],
  [{'t': 'English Editions', 'h': 'en/'}], en_cats + ['Where can I buy them?'])
E('buy', 'Where can I buy them?',
  'Directly from us: every English edition has a “Buy direct” button with its price on the English Editions page. You pay with the methods shown at checkout and can download the EPUB right away.\n' +
  f'{en_gp} of {len(en_books)} titles are also available on Google Play Books. We sell directly {one(r"You can buy directly from us (.*?)[.]", en_main)}. In other countries, please use Google Play Books where available.',
  ['buy', 'purchase', 'order', 'where', 'google play', 'play books', 'available', 'when', 'release', 'store', 'shop', 'pay', 'payment', 'download', 'amazon', 'kindle', 'price', 'cost'],
  [{'t': 'English Editions', 'h': 'en/'}], ['Which books are available in English?', 'Is there a print edition?'])
if 'There are no delivery costs for e-books' not in open(f'{SITE}/en/terms.html', encoding='utf-8').read():
    sys.exit('chatbot_kb: “no delivery costs” steht nicht mehr in en/terms.html')
E('shipping', 'Are there delivery costs?',
  'The English editions are e-books, so there are no delivery costs. You can download your book right after payment.\n' +
  f'We sell directly {one(r"You can buy directly from us (.*?)[.]", en_main)}. In other countries, please use Google Play Books where available.',
  ['shipping', 'delivery', 'deliver', 'ship', 'postage', 'shipping cost', 'delivery cost', 'delivery costs', 'how much is shipping'],
  [{'t': 'Terms', 'h': 'en/terms.html'}], ['Where can I buy them?', 'Is there a print edition?'])
E('formats', 'Is there a print edition?',
  'The English editions are e-books. ' + 'You get an EPUB file without copy protection. It works on most e-readers and reading apps, and on Kindle via “Send to Kindle”. There is no English print edition yet. The German originals are available as e-books and in print on the German website.',
  ['print', 'paperback', 'hardcover', 'printed', 'ebook', 'e book', 'e-book', 'format', 'formats', 'german', 'original', 'deutsch'],
  [{'t': 'German website', 'h': 'index.html'}], ['Where can I buy them?', 'Contact'])
E('authors', 'Which authors are there?',
  'English editions are available by: ' + ', '.join(en_authors) + '. According to the legal notice, some books are published under pen names.\nName an author and I will show you the books.',
  ['author', 'authors', 'writer', 'writers', 'pen name', 'pseudonym', 'who wrote'], None, en_authors[:4])
E('contact', 'Contact', f'740 Publishing\n{en_addr}\nEmail: {mail}' + ('\nSocial media: ' + ', '.join(x["t"] for x in social) + '.' if social else ''),
  ['contact', 'email', 'e mail', 'mail', 'address', 'reach', 'write', 'message', 'phone', 'instagram', 'tiktok', 'linktree', 'social media', 'question'],
  en_contact + social, ['Review copies', 'Which books are available in English?'])
E('press', 'Review copies', f'Do you write about books, run a book blog or a Bookstagram or BookTok channel? 740 Publishing offers review copies as e-book or print. Just email {mail}.',
  ['review', 'review copy', 'review copies', 'press', 'blogger', 'blog', 'bookstagram', 'booktok', 'influencer', 'arc'],
  [{'t': 'Request a copy', 'h': f'mailto:{mail}?subject=Review%20copy'}], ['Contact'])
E('publisher', 'Who is 740 Publishing?', f'740 Publishing is an independent publisher from Lingen (Ems), Germany. ' + (en_lead.split('.')[0] + '.' if en_lead else ''),
  ['publisher', 'who are you', 'about', 'company', 'lingen', 'germany', 'independent', '740'], [{'t': 'German website', 'h': 'index.html'}], ['Which books are available in English?', 'Contact'])
E('legal', 'Legal notice and privacy', 'You will find our legal notice, privacy policy, terms and conditions and withdrawal information here.',
  ['legal', 'legal notice', 'imprint', 'impressum', 'privacy', 'gdpr', 'owner', 'terms', 'withdraw', 'withdrawal', 'refund', 'return', 'cancel'], [{'t': 'Legal notice', 'h': 'en/legal-notice.html'}, {'t': 'Privacy', 'h': 'en/privacy.html'}, {'t': 'Terms', 'h': 'en/terms.html'}, {'t': 'Withdrawal information', 'h': 'en/withdrawal.html'}], ['Contact'])
E('bot', 'Who are you?', 'I am an automated assistant. I run only in your browser, use no cookies and do not store or send what you type. I only answer with information from this website and I am not a consultant.',
  ['who are you', 'bot', 'chatbot', 'assistant', 'ai', 'human', 'stored', 'cookies'], None, ['Which books are available in English?', 'Contact'])
E('thanks', 'Thanks', 'You are welcome! Feel free to ask more.', ['thanks', 'thank', 'great', 'perfect', 'bye'])
kb_en = {
    'titel': '740 Publishing · Assistant',
    'begruessung': 'Hi! I am the automated assistant of 740 Publishing. Ask me about our English editions, authors, where to buy them, or how to contact us.',
    'vorschlaege': ['Which books are available in English?', 'Where can I buy them?', 'Contact'],
    'nachBuch': ['Where can I buy them?', 'Which books are available in English?', 'Contact'],
    'fallback': {'a': f'Sorry, I could not find that on this website. Try a book title, an author or a topic, or email the publisher: {mail}', 'links': en_contact, 'next': ['Which books are available in English?', 'Where can I buy them?', 'Contact']},
    'katalog': {'t': 'All English Editions', 'h': 'en/'},
    'kategorien': {c: {'c': c, 'k': EN_KAT.get(c, [c.lower()])} for c in en_cats},
    'faq': en_faq,
    'buecher': en_books,
}
kb = {'sprachen': {'de': kb, 'en': kb_en}}
for f in faq + en_faq:
    if any(not re.search(r'\w', z) for z in f['a'].split('\n')):
        sys.exit(f'chatbot_kb: Antwort „{f["id"]}“ enthält eine leere Zeile oder nur Satzzeichen')

out = f'{SITE}/chatbot-wissen.js'
with open(out, 'w', encoding='utf-8') as fh:
    fh.write('/* Automatisch erzeugt von _werkstatt/gen/chatbot_kb.py aus den Seiteninhalten. Nicht von Hand ändern. */\n')
    fh.write('window.ChatbotWissen=' + json.dumps(kb, ensure_ascii=False, separators=(',', ':')) + ';\n')
print('chatbot', len(books), 'Bücher,', len(faq), 'FAQ,', len(en_books), 'EN-Titel,', len(en_faq), 'EN-FAQ,', os.path.getsize(out), 'Bytes')
