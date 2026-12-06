"""Lulu-Cover (A5 = 5.83 x 8.27 in, 60# weiss, 444 PPI) aus den vorhandenen Fullcovern bauen.
Rückseite und Front werden 1:1 (300 dpi) übernommen, nur Rücken/Gesamtmaß an Lulu angepasst.
Lulu-Formeln (help.api.lulu.com, 'How is spine width calculated'):
  Softcover:  Rücken = Seiten/444 + 0.06 in;  Breite = 2*5.83 + 2*0.125 + Rücken;  Höhe = 8.27 + 0.25
  Casewrap:   Rücken laut Tabelle;            Breite = 2*5.83 + 2*0.875 + Rücken;  Höhe = 8.27 + 1.75
Geprüft gegen Lulu-API-Werte aus dem Shop (SC 244 S.: 318,0 x 216,41 mm; HC 294 S.: 364,44 x 254,51 mm)."""
import sys, json, io
import numpy as np
from PIL import Image
import img2pdf

DPI = 300
MM = DPI / 25.4
TRIM_W, TRIM_H = 5.83, 8.27
HC_TABLE = [(24, 84, .25), (84, 140, .5), (140, 168, .625), (169, 194, .6875), (195, 222, .75), (223, 250, .8125),
            (251, 278, .875), (279, 306, .9375), (307, 334, 1.0), (335, 360, 1.0625), (361, 388, 1.125),
            (389, 416, 1.1875), (417, 444, 1.25), (445, 472, 1.3125), (473, 500, 1.375), (501, 528, 1.4375),
            (529, 556, 1.5), (557, 582, 1.5625), (583, 610, 1.625), (611, 638, 1.6875), (639, 666, 1.75)]


def even(p):
    return p + (p % 2)


def spine_in(kind, pages):
    p = even(pages)
    if kind == 'sc':
        return p / 444 + 0.06
    for a, b, s in HC_TABLE:
        if a <= p <= b:
            return s
    raise ValueError(p)


def build(src_jpg, kind, pages, out_pdf, out_prev):
    src = np.asarray(Image.open(src_jpg).convert('RGB'))
    Hs, Ws, _ = src.shape
    outer_s_mm = 3.0 if kind == 'sc' else 19.0           # Beschnitt bzw. Einschlag der Vorlage
    outer_t_in = 0.125 if kind == 'sc' else 0.875
    sp = spine_in(kind, pages)
    Wt_in = 2 * TRIM_W + 2 * outer_t_in + sp
    Ht_in = TRIM_H + 2 * outer_t_in
    Wt, Ht = round(Wt_in * DPI), round(Ht_in * DPI)
    xL = round((outer_t_in + TRIM_W) * DPI)              # Falz Rückseite/Rücken im Ziel
    St = Wt - 2 * xL                                     # Rückenbreite im Ziel (px)
    L = round((outer_s_mm + 148.0) * MM)                 # Rückseite inkl. Rand in der Vorlage
    Ss = Ws - 2 * L
    if St > Ss:
        raise SystemExit(f'{src_jpg}: Lulu-Rücken breiter als Vorlage ({St}>{Ss}px) – nicht automatisch')
    c0 = L + (Ss - St) // 2
    core = np.concatenate([src[:, :L], src[:, c0:c0 + St], src[:, Ws - L:]], axis=1)
    padx = xL - L
    pady_total = Ht - Hs
    pt, pb = pady_total // 2, pady_total - pady_total // 2
    if padx < 0 or pt < 0:
        raise SystemExit('Vorlage größer als Ziel – nicht vorgesehen')
    out = np.pad(core, ((pt, pb), (padx, padx), (0, 0)), mode='reflect')
    assert out.shape[:2] == (Ht, Wt), (out.shape, Ht, Wt)
    im = Image.fromarray(out)
    buf = io.BytesIO(); im.save(buf, 'JPEG', quality=95, dpi=(DPI, DPI))
    layout = img2pdf.get_layout_fun((img2pdf.in_to_pt(Wt_in), img2pdf.in_to_pt(Ht_in)))
    with open(out_pdf, 'wb') as f:
        f.write(img2pdf.convert(buf.getvalue(), layout_fun=layout))
    p = im.copy(); p.thumbnail((1400, 1000)); p.save(out_prev, quality=85)
    return dict(art=kind, seiten=pages, seiten_lulu=even(pages), ruecken_in=round(sp, 4), ruecken_mm=round(sp * 25.4, 2),
                breite_mm=round(Wt_in * 25.4, 2), hoehe_mm=round(Ht_in * 25.4, 2),
                ruecken_vorlage_mm=round(Ss / MM, 2), rand_aufgefuellt_mm=round(padx / MM, 2),
                oben_unten_aufgefuellt_mm=round(pt / MM, 2))


if __name__ == '__main__':
    books = json.loads(sys.argv[1])
    res = {}
    for key, pages in books.items():
        for kind in ('sc', 'hc'):
            r = build(f'/tmp/lulu/src/{key}_{kind}-000.jpg', kind, pages,
                      f'/tmp/lulu/out/{key}_Lulu_Cover_{"Softcover" if kind == "sc" else "Hardcover"}.pdf',
                      f'/tmp/lulu/out/{key}_{kind}_prev.jpg')
            res[f'{key}_{kind}'] = r
    print(json.dumps(res, indent=1, ensure_ascii=False))
