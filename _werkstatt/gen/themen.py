# Themenregale der Startseite (Karussell „Welche Bücher suchst du?“) und der Brotkrumen auf den Buchseiten.
# Jedes Buch steht in genau einem Regal. Neues Buch: Schlüssel hier eintragen, sonst bricht der Bau mit einer klaren Meldung ab.
# (id, Name, Kurztext, [Schlüssel]); Reiseführer kommen automatisch aus der Kategorie.
from catalog import CAT, SERIES_OF
THEMEN=[
 ('reisefuehrer','Reiseführer','Geheimtipps abseits der Touristenpfade',[x[0] for x in CAT if x[3]=='Reiseführer']),
 ('romane','Romane','Vom Kleinstadtroman bis zur Dark Romance',['karma','glueck','ordnung','pech','katastrophe','leise','licht-schatten','k-freizeitpark','sizilien','jenseits','jabari','krone','sucht','system','schwarzes-wasser','blut-asphalt']),
 ('thriller','Thriller & Krimis','Spannung, Psychologie und dunkle Geheimnisse',['aurora','emilia','gaertner','manuskript','koenige','wns']),
 ('fantasy','Fantasy & Science-Fiction','Verborgene Welten, Abenteuer, Zukunft',['fenster','schoepfer','tuer','karten']),
 ('fachbuecher','Fachbücher','Standardwerke zum Lernen und Nachschlagen',['kifferbibel','k-drogen','piercing','selbstversorger','ki']),
 ('psychologie','Psychologie & Leben','Denken, Beziehungen und Persönlichkeit',['mindset','psychologie','spiel','liebe','erwachsen','unsichtbarkeit','zurueck-ins-leben','digitale-erschoepfung','k-schoenheit','mensch']),
 ('spiritualitaet','Spiritualität','Astrologie, Tarot, Rituale und innere Ruhe',['grenzen','notfall','kompass','zeichen','k-astrologie','schamanismus','rituale','tarot','spiritualitaet','verborgene','restzweifel']),
 ('fitness','Fitness & Körper','Training, Ernährung und Selbstoptimierung',['uebermensch','powerfrau','optimierte','fitness','koerperkult']),
 ('gesellschaft','Gesellschaft & Kultur','Debatten, Popkultur und Zeitgeschehen',['k-kifft','k-rap','underground','algorithmus','toleranz','kippt','gta','fussball']),
 ('genuss','Essen & Trinken','Die Kulturgeschichte unseres Alltags',['k-kaffee','bier','brot']),
]
_alle=[k for *_,ks in THEMEN for k in ks]; _cat={x[0] for x in CAT}
assert len(_alle)==len(set(_alle)), ('Buch in zwei Regalen',[k for k in set(_alle) if _alle.count(k)>1])
assert set(_alle)==_cat, ('themen.py anpassen – ohne Regal:',_cat-set(_alle),'unbekannt:',set(_alle)-_cat)
THEMA_VON={k:(i,n) for i,n,_,ks in THEMEN for k in ks}
