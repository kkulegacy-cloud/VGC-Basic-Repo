#!/usr/bin/env python3
"""Labelled full frames + paginated contact sheets from hyperframes snapshots. Usage: make_sheets.py <preview_dir> <version> <total_s>"""
import glob, sys, os
from PIL import Image, ImageDraw, ImageFont
d, V, TOTAL = sys.argv[1], sys.argv[2], sys.argv[3]
fonts = glob.glob('/usr/share/fonts/**/*Bold*.ttf', recursive=True) + glob.glob('/usr/share/fonts/**/*.ttf', recursive=True)
F = lambda s: ImageFont.truetype(fonts[0], s)
META = [  # (scene, time, VO line / motion note)
 ("S1 Hook","0.1","VO: 'Ada medical card,' | baris 1 sudah ada"),
 ("S1 Hook","1.8","VO: 'tapi kat kaunter' | baris 2 naik"),
 ("S1 Hook","3.3","VO: 'masih kena bayar?' | panel kaunter + '?'"),
 ("S2 Persoalan","4.2","VO: 'Itu mungkin' | panel kaca masuk"),
 ("S2 Persoalan","5.3","VO: 'deductible.' | tekanan + garis bawah"),
 ("S3 Penerangan","7.0","VO: 'Deductible ialah jumlah yang…'"),
 ("S3 Penerangan","8.9","VO: 'anda bayar dulu' | langkah 1"),
 ("S3 Penerangan","10.8","VO: 'takaful tanggung baki bil…' | langkah 2"),
 ("S4 Contoh","12.6","VO: 'Contohnya, deductible…' | tajuk"),
 ("S4 Contoh","14.3","VO: '…lima ribu ringgit.' | RM5,000 mendarat"),
 ("S4 Contoh","15.5","VO: 'Lima ribu pertama anda bayar,' | bar terisi"),
 ("S4 Contoh","18.0","VO: 'selebihnya ditanggung ikut had pelan.'"),
 ("S5 Bukan deposit","20.2","VO: 'Ia bukan deposit,' | ikon pulang"),
 ("S5 Bukan deposit","21.1","VO: 'jadi tak dipulangkan.' | baris 2 naik"),
 ("S5 Bukan deposit","22.2","ikon pulang dipangkah"),
 ("S6 CTA","23.4","VO: 'Semak deductible…' | tajuk CTA"),
 ("S6 CTA","24.8","VO: '…dalam pelan anda.' | Deductible ditanda"),
 ("S6 CTA","25.8","hold akhir selepas VO (VO tamat 25.08s)"),
]
os.makedirs(f'{d}/full', exist_ok=True); os.makedirs(f'{d}/sheets', exist_ok=True)
files = []
for sc, t, n in META:
    f = glob.glob(f'{d}/raw/frame-*-at-{t}s.png') or glob.glob(f'{d}/raw/frame-*-at-{float(t):g}s.png'); assert f, t; files.append(f[0])
thumbs = []
for i, (f, (sc, t, n)) in enumerate(zip(files, META), 1):
    im = Image.open(f).convert('RGB').resize((1080, 1920))
    im.save(f'{d}/full/{i:02d}_{sc.split()[0]}_t{t}s.jpg', quality=92)
    c = Image.new('RGB', (540, 1090), (16, 24, 36)); c.paste(im.resize((540, 960)), (0, 0)); dr = ImageDraw.Draw(c)
    dr.text((14, 966), f"#{i}  {sc}", font=F(30), fill=(140, 223, 255))
    dr.text((14, 1006), f"{V} · output {t}s / {TOTAL}s", font=F(26), fill=(242, 251, 255))
    dr.text((14, 1046), n[:52], font=F(19), fill=(190, 205, 220)); thumbs.append(c)
pages = [thumbs[i:i+4] for i in range(0, len(thumbs), 4)]
for p, ts in enumerate(pages, 1):
    sh = Image.new('RGB', (1080, 2180), (16, 24, 36))
    for k, c in enumerate(ts): sh.paste(c, ((k % 2) * 540, (k // 2) * 1090))
    sh.save(f'{d}/sheets/contact_sheet_p{p}_of_{len(pages)}.jpg', quality=88)
print(len(files), len(pages))
