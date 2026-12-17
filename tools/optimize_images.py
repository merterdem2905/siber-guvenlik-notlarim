"""Gerçek fotoğrafları siteye uygun WebP'ye çevirir.
Kullanım: python3 tools/optimize_images.py <kaynak_klasor>
Kaynak klasördeki dosya adları (uzantısız) şunlardan biri olmalı; assets/img/ içindeki yer tutucuların üzerine yazılır:
hero, dogum-gunu, nisan, soz, baby-shower, cocuk-parti, ozel-davet, teklif, hakkimizda
Sonra:  python3 tools/build.py   (boyutlar sayfalara yansır)"""
import sys, os
from PIL import Image, ImageOps
src = sys.argv[1]; out = os.path.join(os.path.dirname(__file__), "..", "assets", "img")
for f in sorted(os.listdir(src)):
    name, ext = os.path.splitext(f)
    if ext.lower() not in (".jpg", ".jpeg", ".png", ".webp"): continue
    im = ImageOps.exif_transpose(Image.open(os.path.join(src, f))).convert("RGB")
    big = 2000 if name == "hero" else 1200
    im.thumbnail((big, big * 2), Image.LANCZOS)
    im.save(os.path.join(out, name + ".webp"), "WEBP", quality=82, method=6)
    sm = im.copy(); sm.thumbnail((800, 1600), Image.LANCZOS)
    sm.save(os.path.join(out, name + "-800.webp"), "WEBP", quality=80, method=6)
    print("✓", name, im.size)
