# Regale der englischen Seite (Karussell „What would you like to read?“). Jedes Buch aus english_data.EN steht in genau einem Regal,
# sonst bricht der Bau ab. (id, Name, Kurztext, [Schlüssel]); dazu die Reihen, die innerhalb eines Regals zusammenstehen.
from english_data import EN
THEMEN_EN=[
 ('travel','Travel Guides','Places off the beaten track, country by country',['usa','italy','spain','greece','turkey','canada','brazil','indonesia','thailand','vietnam','japan','china','mexico','colombia','ecuador','peru','emigrate']),
 ('novels','Novels','From small-town stories to dark romance',['karma','luck','order','bad-luck','catastrophe','see-nothing','light-shadow','theme-park','sicily','beyond-sky','jabari','crown','addiction','black-water','blood-asphalt']),
 ('thrillers','Thrillers & Mysteries','Suspense, psychology and dark secrets',['aurora','second-emilia','gardeners','manuscript','kings','nomen']),
 ('fantasy','Fantasy & Science Fiction','Hidden worlds, adventures and the future',['window','door','maps']),
 ('handbooks','Handbooks','Comprehensive guides for learning and reference',['drugs','piercing','gardening','ai','delegation']),
 ('psychology','Psychology & Life','Thinking, relationships and personality',['psych','game','love','grown-up','invisibility','back-to-life','digital-exhaustion','beauty','human']),
 ('spirituality','Spirituality','Astrology, rituals and inner calm',['spirit','astrology','shamanism','rituals','hidden-within','lingering-doubt']),
 ('fitness','Fitness & Body','Training, nutrition and self-improvement',['superhuman','power-woman','optimized','fitness','body-cult']),
 ('society','Society & Culture','Debates, pop culture and our times',['gen-algorithm','tolerance','gta','soccer']),
 ('food-drink','Food & Drink','The cultural history of what we enjoy every day',['coffee','beer']),
]
SERIES_EN=[
 ('The Hidden Side of the World',['usa','italy','spain','greece','turkey','canada','brazil','indonesia','thailand','vietnam','japan','china','mexico','colombia','ecuador','peru']),
 ('The Konstanze Frey Series',['karma','luck','order','bad-luck','catastrophe']),
 ('The Project Series by Victor Cross',['superhuman','power-woman','optimized']),
]
_a=[k for *_,ks in THEMEN_EN for k in ks]; _d={x[0] for x in EN}
assert len(_a)==len(set(_a)), ('Buch in zwei Regalen',[k for k in set(_a) if _a.count(k)>1])
assert set(_a)==_d, ('themen_en.py anpassen – ohne Regal:',_d-set(_a),'unbekannt:',set(_a)-_d)
