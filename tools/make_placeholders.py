"""Yer tutucu görselleri üretir (gerçek Instagram fotoğrafları gelene kadar).
Gerçek fotoğraf eklemek için aynı adla assets/img/ içine .webp koyun
(ya da tools/optimize_images.py ile kaynak klasörden dönüştürün)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import os, random

OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "img")
# slug: (w, h, üst renk, alt renk, vurgu renkleri)
SET = {
 "hero":        (2000, 1200, (246,232,224), (214,176,150), [(255,250,242),(232,196,184),(212,178,120)]),
 "dogum-gunu":  (1200, 1500, (250,226,226), (226,170,170), [(255,244,240),(240,200,195),(212,178,120)]),
 "nisan":       (1200, 900,  (244,236,226), (206,178,140), [(255,252,246),(226,196,160),(190,150,100)]),
 "soz":         (1200, 1500, (240,230,232), (200,160,170), [(252,244,244),(222,184,190),(214,184,130)]),
 "baby-shower": (1200, 1200, (232,238,242), (190,206,216), [(250,252,252),(206,222,230),(232,214,190)]),
 "cocuk-parti": (1200, 900,  (252,236,214), (232,184,150), [(255,248,236),(244,206,170),(222,170,170)]),
 "ozel-davet":  (1200, 1500, (236,228,218), (170,140,110), [(250,244,234),(210,184,150),(214,184,130)]),
 "teklif":      (1200, 1500, (248,232,228), (216,176,160), [(255,248,242),(236,200,188),(212,178,120)]),
 "hakkimizda":  (1200, 1500, (246,236,226), (208,176,146), [(255,250,242),(232,200,176),(212,178,120)]),
}
rnd = random.Random(7)

def lerp(a,b,t): return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))

def make(slug, w, h, top, bot, acc):
    ys = np.linspace(0,1,h)[:,None,None]
    t = np.array(top)[None,None,:]; b = np.array(bot)[None,None,:]
    base = (t + (b-t)*ys*np.ones((h,w,1))).astype("uint8")
    img = Image.fromarray(base).convert("RGB")
    # yumuşak bokeh daireleri
    layer = Image.new("RGBA",(w,h),(0,0,0,0)); d = ImageDraw.Draw(layer)
    for _ in range(26):
        r = rnd.randint(int(min(w,h)*.04), int(min(w,h)*.16))
        x, y = rnd.randint(0,w), rnd.randint(0,h)
        c = rnd.choice(acc); d.ellipse((x-r,y-r,x+r,y+r), fill=c+(rnd.randint(40,110),))
    layer = layer.filter(ImageFilter.GaussianBlur(min(w,h)*.012))
    img = Image.alpha_composite(img.convert("RGBA"), layer)
    # arch (kemer) fon — organizasyon dekorunu çağrıştırır
    arch = Image.new("RGBA",(w,h),(0,0,0,0)); d = ImageDraw.Draw(arch)
    aw, ah = int(w*.46), int(h*.62); ax, ay = (w-aw)//2, int(h*.2)
    d.rounded_rectangle((ax,ay,ax+aw,ay+ah+60), radius=aw//2, fill=(255,250,244,120), outline=(212,178,120,170), width=3)
    d.rounded_rectangle((ax+26,ay+26,ax+aw-26,ay+ah+60), radius=aw//2-26, outline=(255,255,255,130), width=2)
    arch = arch.filter(ImageFilter.GaussianBlur(1.2))
    img = Image.alpha_composite(img, arch).convert("RGB")
    # film greni
    n = np.random.default_rng(3).normal(0,5,(h,w,1))
    img = Image.fromarray(np.clip(np.asarray(img).astype("float")+n,0,255).astype("uint8"))
    # etiket
    d = ImageDraw.Draw(img)
    try: f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", max(16,w//62))
    except Exception: f = ImageFont.load_default()
    txt = "ÖRNEK GÖRSEL · GERÇEK FOTOĞRAF EKLENECEK"
    tw = d.textlength(txt, font=f)
    d.text(((w-tw)/2, h-int(h*.05)), txt, fill=(120,92,70), font=f)
    path = os.path.join(OUT, slug + ".webp")
    img.save(path, "WEBP", quality=80, method=6)
    # küçük sürüm (mobil srcset)
    sm = img.resize((800, int(800*h/w)), Image.LANCZOS)
    sm.save(os.path.join(OUT, slug + "-800.webp"), "WEBP", quality=78, method=6)
    print(slug, os.path.getsize(path)//1024, "KB")

for k,v in SET.items(): make(k,*v)
