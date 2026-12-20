#!/usr/bin/env python3
# Kleine WebP-Fassungen der Cover für die Startseite (covers/klein/). Die JPGs bleiben für Buchseiten, Google und Teilen-Vorschau.
# Aufruf im Website-Ordner nach neuen oder geänderten Covern, vor build.py: python3 _werkstatt/gen/kleinbilder.py   (braucht cwebp)
import glob, os, shutil, subprocess
from concurrent.futures import ThreadPoolExecutor
CW = shutil.which('cwebp') or '/opt/homebrew/bin/cwebp'
os.makedirs('covers/klein', exist_ok=True)
jobs = []
for q in sorted(glob.glob('covers/cat/*.jpg') + glob.glob('covers/cov_*.jpg') + glob.glob('covers/wall/*.jpg')):
    z = 'covers/klein/' + q[7:-4].replace('/', '-') + '.webp'
    if not os.path.exists(z) or os.path.getmtime(z) < os.path.getmtime(q): jobs.append((q, z))
def mach(j):
    q, z = j
    gr = [] if '/wall/' in q else ['-resize', '400', '600']
    subprocess.run([CW, '-quiet', '-q', '80', '-m', '6', '-sharp_yuv', *gr, q, '-o', z], check=True)
with ThreadPoolExecutor(4) as p: list(p.map(mach, jobs))
print('kleinbilder', len(jobs), 'neu')
