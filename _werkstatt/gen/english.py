# Baut site/en/index.html (English Editions). Aufruf: python3 gen/english.py $S
# Cover liegen als 600 px breite JPG/WebP unter covers/en/<key>.{jpg,webp}.
# Kaufknöpfe: eigener Shop (gen/shop_en.json) zuerst, dazu Google Play (GPLAY) und weitere Händler (D2D). Kategorien: gen/themen_en.py.
import html, json, sys, os
S=sys.argv[1]
BASE='https://740publishing.de/'
CSSV='1797130000'
SHOP='https://shop.740publishing.de/kaufen/'
e=html.escape
from english_data import *
from themen_en import THEMEN_EN, SERIES_EN
# Preise und Artikelnummern des eigenen Shops (erzeugt von 740-shop/werkzeuge/katalog_bauen.py --englisch …)
SHOP_EN=json.load(open(f'{S}/gen/shop_en.json'))
ED={b[0]:b for b in EN}
def card(k):
    _,t,sub,a,sec,d=ED[k]
    u=GPLAY.get(k); ub=D2D.get(k); sh=SHOP_EN.get(k)
    btn=[]
    if sh: btn.append(f'<a class="buy sm" href="{SHOP}{sh["sku"]}"><span class="fmt">E-book €{sh["preis"]}</span><span class="shop">Buy direct</span></a>')
    if u: btn.append(f'<a class="buy sm" href="{e(u)}" target="_blank" rel="noopener"><span class="fmt">E-book</span><span class="shop">Google Play Books</span></a>')
    if ub: btn.append(f'<a class="buy sm" href="{e(ub)}" target="_blank" rel="noopener"><span class="fmt">E-book</span><span class="shop">More stores</span></a>')
    assert btn, f'{k}: kein Kaufweg'
    return (f'<article class="mini enbook" id="{k}"><picture><source srcset="../covers/en/{k}.webp" type="image/webp">'
            f'<img class="cover" src="../covers/en/{k}.jpg" alt="Cover of “{e(t)}” by {e(a)}" width="100" height="150" loading="lazy" decoding="async"></picture>'
            f'<div class="info"><h3><a href="#{k}">{e(t)}</a></h3>{f"<p class=\"ensub\">{e(sub)}</p>" if sub else ""}<p class="author">{e(a)}</p>'
            +(f'<p class="ab">€{sh["preis"]}</p>' if sh else '')+f'<p class="mblurb">{e(d)}</p><div class="buys">{"".join(btn)}</div></div></article>')
def nb(n): return f'{n} book'+('' if n==1 else 's')
secs=''; shelf=''
for tid,name,txt,ks in THEMEN_EN:
    gr=[(n,[k for k in sk if k in ks]) for n,sk in SERIES_EN]; gr=[(n,g) for n,g in gr if len(g)>1]
    inr={k for _,g in gr for k in g}; rest=[k for k in ks if k not in inr]
    bl=''.join(f'<div class="regal"><h3 class="regalh">{"" if "Series" in n else "Series: "}{e(n)} <span>{len(g)} volumes</span></h3><div class="minigrid">{"".join(map(card,g))}</div></div>' for n,g in gr)
    if rest: bl+=f'<div class="regal">{(f"""<h3 class="regalh">More title{"s" if len(rest)>1 else ""}</h3>""" if gr else "")}<div class="minigrid">{"".join(map(card,rest))}</div></div>'
    secs+=f'<section class="catsec" id="kat-{tid}" aria-labelledby="kh-{tid}"><h2 class="sech" id="kh-{tid}" tabindex="-1">{e(name)} <span>{nb(len(ks))}</span></h2>{bl}</section>\n'
    fan=[]
    for k in ks:
        if ED[k][3] not in [ED[x][3] for x in fan]: fan.append(k)
    fan=(fan+[k for k in ks if k not in fan])[:3]
    im=''.join(f'<img src="../covers/en/{k}.webp" alt="" width="100" height="150" loading="lazy" decoding="async">' for k in fan)
    shelf+=f'<li><a class="kat" href="#kat-{tid}"><span class="fan" aria-hidden="true">{im}</span><b>{e(name)}</b><span class="kt">{e(txt)}</span><span class="kn">{nb(len(ks))}</span></a></li>'
# Browser-Logik des Regals: dieselbe wie auf der Startseite (index_tpl.html), nur die zwei sichtbaren Wörter sind englisch
_tpl=open(f'{S}/gen/index_tpl.html').read()
REGAL_JS=_tpl[_tpl.index("(function(){\n  // Bücherregal:"):_tpl.index("(function(){\n  var dlg=")]
assert REGAL_JS.count("(total===1?' Buch':' Bücher')")==1
REGAL_JS=REGAL_JS.replace("(total===1?' Buch':' Bücher')","(total===1?' book':' books')")
def _offers(k):
    o=[]
    if k in SHOP_EN: o.append({"@type":"Offer","url":SHOP+SHOP_EN[k]["sku"],"price":SHOP_EN[k]["preis"],"priceCurrency":"EUR","availability":"https://schema.org/InStock","seller":{"@type":"Organization","name":"740 Publishing"}})
    if GPLAY.get(k): o.append({"@type":"Offer","url":GPLAY[k],"availability":"https://schema.org/InStock","seller":{"@type":"Organization","name":"Google Play Books"}})
    return o
ld={"@context":"https://schema.org","@graph":[{"@type":"Book","name":t,**({"alternativeHeadline":sub} if sub else {}),"author":{"@type":"Person","name":a},"inLanguage":"en","bookFormat":"https://schema.org/EBook","image":BASE+f"covers/en/{k}.jpg","url":BASE+f"en/#{k}","publisher":{"@type":"Organization","name":"740 Publishing"},"offers":_offers(k)} for k,t,sub,a,sec,d in EN]}
LAENDER='in the EU, Iceland, Liechtenstein, Norway, Switzerland, the US, Canada, Australia and New Zealand'
import picks as _pk
_PB=[{'k':k,'t':t,'a':a,'g':sec,'cov':f'../covers/en/{k}.jpg','href':f'#{k}','d':d} for k,t,sub,a,sec,d in EN]
_PBK={b['k']:b for b in _PB}
TICKER=_pk.ticker([_PBK[k] for k in EN_FEATURED if k in _PBK],'Featured','English Editions','Featured English Editions')
PICKS=_pk.picks(_PB,{'lang':'en','aria':'Book recommendations','day':'Our pick of the day','rnd':'Discover a random book','again':'↻ Another one','more':'View this book →'})
page=f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>English Editions – 740 Publishing</title>
<meta name="description" content="English e-book editions from 740 Publishing: novels and nonfiction by Konstanze Frey, Friedhelm Westerkamp, Evan J. Moore and more. Buy direct from the publisher as an EPUB.">
<link rel="canonical" href="{BASE}en/">
<link rel="alternate" hreflang="en" href="{BASE}en/">
<link rel="alternate" hreflang="de" href="{BASE}">
<meta name="theme-color" content="#0b0a08">
<meta property="og:type" content="website">
<meta property="og:title" content="English Editions – 740 Publishing">
<meta property="og:description" content="English e-book editions from 740 Publishing. Buy direct from the publisher as an EPUB.">
<meta property="og:image" content="{BASE}logo.png">
<meta property="og:url" content="{BASE}en/">
<meta property="og:locale" content="en_US">
<link rel="icon" href="../logo-small.png">
<link rel="stylesheet" href="../style.css?v={CSSV}">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False).replace("</","<\\/")}</script>
</head>
<body>
<header class="top"><div class="wrap"><a class="brand" href="../"><img src="../logo-small.png" alt="740 Publishing" width="52" height="40"><span>740 Publishing</span></a><nav><a href="#katalog">Books</a><a class="nav-opt" href="#kat-novels">Novels</a><a class="nav-opt" href="#kat-travel">Travel guides</a><a href="../" hreflang="de" lang="de" title="Deutsche Startseite">DE</a></nav></div></header>
<main>
  {TICKER}
  <section class="sec wrap enintro">
    <p class="eyebrow">740 Publishing</p>
    <h1 class="sech">English Editions</h1>
    <hr class="rule">
    <p class="enlead">{len(EN)} titles from our German program, translated into English. Buy them directly from us as e-books and download them right after payment, without copy protection. {sum(1 for k,*_ in EN if GPLAY.get(k))} of them are also available on Google Play Books.</p>
  </section>
  {PICKS}
  <section class="catalog" id="katalog" aria-labelledby="kat-h"><div class="sec wrap">
    <div class="kathead">
      <div><p class="eyebrow">All {len(EN)} books</p><h2 class="sech" id="kat-h">What would you like to read?</h2></div>
      <div class="katnav" hidden><button type="button" class="kpfeil" data-d="-1" aria-label="Previous categories">←</button><button type="button" class="kpfeil kpause" data-aus="Pause the carousel" data-an="Play the carousel" aria-label="Pause the carousel" hidden></button><button type="button" class="kpfeil" data-d="1" aria-label="More categories">→</button></div>
    </div>
    <hr class="rule">
    <ul class="kats" id="kats" aria-label="Categories">{shelf}</ul>
    <div class="katbar">
      <div class="search"><input type="search" id="q" placeholder="Search title, author or topic …" aria-label="Search books" autocomplete="off"><span id="qcount" aria-live="polite"></span></div>
      <a class="btn ghost" id="alleliste" href="#alle-buecher">All books as a list</a>
    </div>
    <div id="alle-buecher">
      <div class="ansicht" id="ansicht" hidden>
        <a class="zurueck" href="#katalog">← All categories</a>
        <div class="chips" role="group" aria-label="View"><button class="chip" type="button" data-v="cover" aria-pressed="true">Covers</button><button class="chip" type="button" data-v="liste" aria-pressed="false">List</button></div>
      </div>
      <p class="noresult" id="noresult" hidden>No book found. Try another word.</p>
{secs}    </div>
    <p class="enhint">Prices in euros. No VAT is charged (small business scheme, section 19 of the German VAT Act). You can buy directly from us {LAENDER}. In other countries, please use Google Play Books where available.</p>
  </div></section>
</main>
<footer class="foot"><div class="wrap"><img src="../logo-small.png" alt="740 Publishing" width="70" height="54"><address>740 Publishing · Burgstraße 12 · 49808 Lingen (Ems) · Germany<br>info@740publishing.de · <a href="https://wa.me/491738072405" target="_blank" rel="noopener">WhatsApp</a></address><nav><a href="legal-notice.html">Legal notice</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a><a href="withdrawal.html">Withdrawal information</a><a href="https://shop.740publishing.de/widerrufen?lang=en" rel="nofollow">Withdraw from contract here</a></nav></div></footer>
<script>
{REGAL_JS}</script>
<script src="../entdecken.js?v=1" defer></script>
<script src="../chatbot.js?v=3" defer></script>
</body>
</html>
'''
os.makedirs(f'{S}/site/en',exist_ok=True)
open(f'{S}/site/en/index.html','w').write(page)
print('english',len(EN))
