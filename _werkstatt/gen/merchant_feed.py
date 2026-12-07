"""Produkt-Feed für Google Merchant Center (auch Microsoft, Pinterest, Meta).

Quelle: katalog.json des Shops (aktive Artikel, Preis) + die fertigen Buchseiten (Beschreibung)
+ ../isbn_register.json (GTIN je Buch und Format; die ISBNs auf den Buchseiten sind teils alte epubli-ISBNs und werden hier nicht genutzt).
Ausgabe: feeds/produkte.xml auf der Website (https://740publishing.de/feeds/produkte.xml).
Aufruf:  python3 _werkstatt/gen/merchant_feed.py [--mit-ebooks]
Ohne --mit-ebooks nur Taschenbuch und Hardcover (E-Books sind nur in kostenlosen Einträgen erlaubt).
Bricht ab, wenn ein Preis nicht auf der Buchseite steht (Google verlangt gleichen Preis auf der Zielseite).
"""
import json
import re
import sys
from pathlib import Path
from xml.sax.saxutils import escape

WEB = Path(__file__).resolve().parents[2]
KATALOG = Path("/Users/Sandro/Documents/740-shop/katalog.json")
SITE = "https://740publishing.de/"
REGISTER = json.loads((Path(__file__).resolve().parents[1] / "isbn_register.json").read_text())["de"]
KAT = {"E-Book": "543542", "Taschenbuch": "543541", "Hardcover": "543541"}  # Medien > Bücher > E-Books / Gedruckte Bücher


def daten(seite: Path) -> dict:
    m = re.search(r'<script type="application/ld\+json">(.*?)</script>', seite.read_text(), re.S)
    return json.loads(m.group(1))["@graph"][0]


def main(mit_ebooks: bool) -> None:
    items = next(iter(json.load(open(KATALOG)).values()))
    zeilen, fehler = [], []
    for i in items:
        if not i.get("aktiv") or (i["art"] == "ebook" and not mit_ebooks):
            continue
        seite = WEB / i["buchseite"].replace(SITE, "")
        html = seite.read_text()
        g = daten(seite)
        preis = f"{i['preis_cent'] / 100:.2f}"
        if preis.replace(".", ",") not in html or f"/kaufen/{i['sku']}" not in html:
            fehler.append(i["sku"])
            continue
        isbn = REGISTER.get(i["key"], {}).get(i["format"], {}).get("isbn", "")
        text = re.sub(r"\s+", " ", g.get("description", "")).strip()
        genre = g.get("genre", "Bücher")
        felder = {
            "g:id": i["sku"],
            "g:title": f"{i['titel']} ({i['format']}) – {i['autor']}"[:150],
            "g:description": (text or i["titel"])[:5000],
            "g:link": i["buchseite"],
            "g:image_link": i["cover_bild"],
            "g:availability": "in_stock",
            "g:price": f"{preis} EUR",
            "g:condition": "new",
            "g:brand": "740 Publishing",
            "g:google_product_category": KAT[i["format"]],
            "g:product_type": f"Bücher > {genre} > {i['format']}",
            "g:item_group_id": i["key"],
        }
        if isbn:
            felder["g:gtin"] = isbn
        else:
            felder["g:identifier_exists"] = "no"
        if i["art"] == "ebook":
            felder["g:is_bundle"] = "no"
        zeilen.append("<item>" + "".join(f"<{k}>{escape(v)}</{k}>" for k, v in felder.items()) + "</item>")
    if fehler:
        sys.exit(f"Preis oder Kauflink fehlt auf der Buchseite: {fehler}")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0">'
           '<channel><title>740 Publishing – Bücher</title><link>https://740publishing.de/</link>'
           '<description>Bücher direkt vom Verlag</description>\n' + "\n".join(zeilen) + "\n</channel></rss>\n")
    ziel = WEB / "feeds" / "produkte.xml"
    ziel.parent.mkdir(exist_ok=True)
    ziel.write_text(xml)
    print(f"{len(zeilen)} Artikel -> {ziel}")


if __name__ == "__main__":
    main("--mit-ebooks" in sys.argv)
