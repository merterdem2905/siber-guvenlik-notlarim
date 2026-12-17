#!/usr/bin/env python3
"""Statik sayfa üreticisi: ortak header/footer/ikonlar tek yerde, çıktı düz HTML.
Çalıştır:  python3 tools/build.py
"""
import os, html
import json
try:
    from PIL import Image
except ImportError:  # Pillow yoksa (örn. Vercel derlemesi) assets/img/dims.json kullanılır
    Image = None

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
IMG = os.path.join(ROOT, "assets", "img")

# ---- Marka / iletişim ayarları (doğrulanınca burayı güncelleyin) ----------
BRAND = "Kukuletta"
INSTAGRAM = "https://www.instagram.com/kukulettaorganizasyon/"
GOOGLE_BIZ = "https://share.google/XJ1UhETInWEJms0oa"   # müşterinin verdiği Google işletme bağlantısı
WA_NUMBER = "905334111665"   # kullanıcı tarafından verildi
PHONE = "+905334111665"   # kullanıcı tarafından verildi
PHONE_TXT = "+90 533 411 16 65"
NOINDEX = True          # demo: arama motorlarına kapalı. Canlıya alırken False yapın.
WA_TEXT = "Merhaba, Kukuletta Organizasyon hakkında bilgi ve teklif almak istiyorum."
WA = f"https://wa.me/{WA_NUMBER}?text=" + WA_TEXT.replace(" ", "%20").replace(",", "%2C")

SERVICES = [
 dict(slug="dogum-gunu", img="dogum-gunu", title="Doğum Günü Organizasyonu", short="Doğum Günü", rich=True,
      tag="Her yaş için, kişiye özel konseptler.",
      desc="Doğum gününüzü, size ve sevdiklerinize özel bir konsept ve dekorla unutulmaz bir kutlamaya dönüştürüyoruz.",
      body="Renk paletinden masa düzenine, pasta alanından karşılama köşesine kadar her detayı bir bütün olarak tasarlıyoruz. Amacımız, davetlilerin kapıdan girdiği anda hikâyenin içine adım atması.",
      points=["Kişiye özel konsept ve renk kurgusu","Dekor, masa ve pasta alanı styling'i","Karşılama ve fotoğraf köşesi tasarımı","Mekâna uygun kurulum ve toplama"]),
 dict(slug="nisan", img="nisan", title="Nişan Organizasyonu", short="Nişan", rich=True,
      tag="Sade zarafetten gösterişli kurgulara.",
      desc="Hayatınızın en özel adımlarından birini zarif, huzurlu ve size ait bir atmosferde karşılıyoruz.",
      body="Nişan; iki ailenin bir araya geldiği, fotoğraflarla yıllarca hatırlanacak bir gün. Mekâna ve zevkinize göre çiçek, ışık ve masa tasarımını uyumlu bir bütün hâlinde kurguluyoruz.",
      points=["Mekâna özel dekor ve çiçek kurgusu","Yüzük/hediye masası ve karşılama alanı","Işıklandırma ve fotoğraf arka planı","Gün boyu koordinasyon"]),
 dict(slug="soz-isteme", img="soz", title="Söz ve İsteme Organizasyonu", short="Söz & İsteme", rich=False,
      tag="Geleneğe saygılı, modern bir dokunuş.",
      desc="Söz ve isteme törenlerini aileler için sıcak, düzenli ve şık bir buluşmaya çeviriyoruz.",
      body="Gelenekleri koruyan, ancak modern bir estetikle sunulan bir kurgu hazırlıyoruz.",
      points=["Söz masası ve ikram alanı tasarımı","Çiçek ve aksesuar düzeni","Karşılama ve fotoğraf köşesi"]),
 dict(slug="baby-shower", img="baby-shower", title="Baby Shower", short="Baby Shower", rich=True,
      tag="Minik misafiri en tatlı şekilde karşılayın.",
      desc="Bebeğin gelişini tatlı, yumuşak ve fotoğraflık bir konseptle kutluyoruz.",
      body="Pastel tonlar, ışıltılı detaylar ve sevgi dolu bir atmosfer: Baby shower'ı hem anne adayı hem de misafirler için keyifli bir buluşmaya dönüştürüyoruz.",
      points=["Cinsiyete uygun ya da nötr konsept seçenekleri","Tatlı masası ve dekor kurgusu","Hediye ve oyun alanı düzeni","Anı fotoğrafı için arka plan"]),
 dict(slug="evlilik-teklifi", img="teklif", title="Evlilik Teklifi", short="Evlilik Teklifi", rich=False,
      tag="Tek bir 'evet' için kusursuz sahne.",
      desc="Hayatınızın en önemli sorusunu sorarken, anın büyüsünü koruyan romantik bir sahne tasarlıyoruz.",
      body="Sürpriz unsurunu bozmadan, gizlilik ve zamanlamayı gözeterek kurgu hazırlıyoruz.",
      points=["Romantik sahne ve ışık tasarımı","Sürprize uygun gizli kurulum","Anı kaydı için uygun açı planı"]),
 dict(slug="cocuk-konsept-parti", img="cocuk-parti", title="Çocuk Konsept Partileri", short="Çocuk Partisi", rich=False,
      tag="Hayal gücüne açılan renkli dünyalar.",
      desc="Çocukların sevdiği karakter ve temalarla, ailelerin de keyif alacağı eğlenceli konsept partiler hazırlıyoruz.",
      body="Tema seçiminden dekora kadar çocuğunuzun hayal dünyasını yansıtan bir parti kurguluyoruz.",
      points=["Tema ve karakter bazlı dekor","Pasta ve ikram masası styling'i","Oyun alanı ve fotoğraf köşesi"]),
 dict(slug="ozel-davet", img="ozel-davet", title="Özel Davet Organizasyonları", short="Özel Davet", rich=False,
      tag="Her özel gün için ölçülü bir şıklık.",
      desc="Kutlama, kına, mezuniyet ve benzeri özel davetleriniz için size özel konseptler geliştiriyoruz.",
      body="Davetin türüne ve misafir sayısına göre ölçeklenebilir, tutarlı bir tasarım dili kuruyoruz.",
      points=["Davete özel konsept geliştirme","Dekor ve masa düzeni","Mekân ve akış koordinasyonu"]),
]
SV = {s["slug"]: s for s in SERVICES}

GALLERY = [  # slug, başlık, kategori etiketi, filtre anahtarları
 ("dogum-gunu","Pudra Tonlarında Kutlama","Doğum Günü","dogum"),
 ("nisan","Altın Detaylı Nişan Masası","Nişan","nisan"),
 ("soz","Söz Günü Şıklığı","Söz & İsteme","nisan"),
 ("baby-shower","Yumuşak Pastel Baby Shower","Baby Shower","baby"),
 ("cocuk-parti","Renkli Konsept Parti","Çocuk Partisi","cocuk"),
 ("ozel-davet","Sıcak Tonlu Özel Davet","Özel Davet","ozel"),
 ("teklif","Romantik Teklif Sahnesi","Evlilik Teklifi","ozel"),
 ("hero","Kemer ve Işık Tasarımı","Dekor & Styling","ozel"),
]
FILTERS = [("all","Tümü"),("dogum","Doğum Günü"),("nisan","Nişan & Söz"),("baby","Baby Shower"),("cocuk","Çocuk Partisi"),("ozel","Özel Davet")]

NAV = [("index.html","Ana Sayfa"),("hakkimizda.html","Hakkımızda"),("hizmetler.html","Hizmetlerimiz"),("galeri.html","Galeri"),("iletisim.html","İletişim")]

# ---- ikonlar --------------------------------------------------------------
ICONS = {
 "arrow":'<path d="M4 12h16M14 6l6 6-6 6"/>',
 "ig":'<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r=".6" fill="currentColor"/>',
 "wa":'<path d="M3 21l1.6-4.6A8.5 8.5 0 1 1 8 19.6L3 21z"/><path d="M9 9.2c.3 2.1 2.6 4.4 4.7 4.7l1.3-1.3-1.9-1-.9.7c-.8-.3-1.7-1.2-2-2l.7-.9-1-1.9L9 9.2z"/>',
 "phone":'<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/>',
 "pin":'<path d="M12 21s7-6.2 7-11.5A7 7 0 0 0 5 9.5C5 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
 "check":'<path d="M5 12.5l4.5 4.5L19 7"/>',
 "close":'<path d="M6 6l12 12M18 6L6 18"/>',
 "prev":'<path d="M15 5l-7 7 7 7"/>',
 "next":'<path d="M9 5l7 7-7 7"/>',
 "sparkle":'<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8z"/><path d="M19 16l.7 1.8L21.5 18.5l-1.8.7L19 21l-.7-1.8-1.8-.7 1.8-.7z"/>',
 "heart":'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/>',
 "cal":'<path d="M4 6h16v14H4zM4 10h16M8 3v4M16 3v4"/>',
 "gem":'<path d="M6 4h12l3 5-9 11L3 9zM3 9h18M9 4l3 5 3-5"/>',
 "smile":'<circle cx="12" cy="12" r="9"/><path d="M8.5 14c1 1.5 2 2 3.5 2s2.5-.5 3.5-2M9 9.5v.5M15 9.5v.5"/>',
 "lock":'<rect x="5" y="11" width="14" height="9" rx="2"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>',
}
def ico(n, cls="ico"):
    return f'<svg class="{cls}" aria-hidden="true" viewBox="0 0 24 24"><use href="assets/sprite.svg#i-{n}"/></svg>'
SPRITE = '<svg xmlns="http://www.w3.org/2000/svg">' + "".join(
    f'<symbol id="i-{k}" viewBox="0 0 24 24">{v}</symbol>' for k,v in ICONS.items()) + '</svg>'

# ---- görsel yardımcıları ---------------------------------------------------
_dim = {}
def dims(slug):
    if slug not in _dim:
        if Image:
            with Image.open(os.path.join(IMG, slug + ".webp")) as im: _dim[slug] = im.size
        else:
            _dim[slug] = tuple(json.load(open(os.path.join(IMG, "dims.json")))[slug])
    return _dim[slug]

def img(slug, alt, sizes="100vw", lazy=True, cls="", full=False):
    w, h = dims(slug)
    sm = os.path.exists(os.path.join(IMG, slug + "-800.webp"))
    srcset = f' srcset="assets/img/{slug}-800.webp 800w, assets/img/{slug}.webp {w}w" sizes="{sizes}"' if sm else ""
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    d = f' data-full="assets/img/{slug}.webp"' if full else ""
    return f'<img{c} src="assets/img/{slug}.webp"{srcset} width="{w}" height="{h}" alt="{html.escape(alt)}" {load}{d}>'

# ---- ortak parçalar --------------------------------------------------------
def header(cur, over=False):
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a>' for h,t in NAV)
    return f'''<header class="hdr{" hdr--over" if over else ""}">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Kukuletta Organizasyon — Ana sayfa"><b>{BRAND}</b><small>Organizasyon</small></a>
    <nav class="nav" id="nav" aria-label="Ana menü">
      {links}
      <a class="btn" href="iletisim.html#teklif"><span>Teklif Al</span></a>
      <div class="nav-foot">@kukulettaorganizasyon</div>
    </nav>
    <button class="burger" aria-expanded="false" aria-controls="nav" aria-label="Menüyü aç"><span></span><span></span><span></span></button>
  </div>
</header>'''

def footer():
    sv = "".join(f'<li><a href="hizmet-{s["slug"]}.html">{s["short"]}</a></li>' for s in SERVICES[:5])
    nav = "".join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    phone = f'<li><a href="tel:{PHONE}">{PHONE_TXT}</a></li>' if PHONE else ''
    return f'''<footer class="ftr">
  <div class="wrap">
    <div class="ftr__grid">
      <div>
        <a class="logo" href="index.html"><b>{BRAND}</b><small>Organizasyon</small></a>
        <p>Hayallerinizi unutulmaz anlara dönüştüren, zarif ve kişiye özel organizasyonlar.</p>
        <div class="soc">
          <a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram'da Kukuletta Organizasyon">{ico("ig")}</a>
          <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp ile yazın">{ico("wa")}</a>
        </div>
      </div>
      <div><h4>Sayfalar</h4><ul>{nav}</ul></div>
      <div><h4>Organizasyonlar</h4><ul>{sv}</ul></div>
      <div><h4>İletişim</h4><ul>{phone}
        <li><a href="{WA}" target="_blank" rel="noopener">WhatsApp ile yazın</a></li>
        <li><a href="{INSTAGRAM}" target="_blank" rel="noopener">@kukulettaorganizasyon</a></li>
        <li><a href="iletisim.html#teklif">Teklif talep formu</a></li></ul></div>
    </div>
    <div class="ftr__bot"><span>© <span id="yr">2026</span> Kukuletta Organizasyon</span><span>Bu site, tanıtım amaçlı hazırlanmış bir tasarım demosudur.</span></div>
  </div>
</footer>
<a class="wa" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp ile iletişime geçin">{ico("wa")}</a>'''

def page(fn, title, desc, body, cur=None, over=False, extra_head="", extra_end="", preload=None):
    robots = '<meta name="robots" content="noindex, nofollow">\n' if NOINDEX else ""
    pre = f'<link rel="preload" as="image" href="assets/img/{preload}.webp" fetchpriority="high">\n' if preload else ""
    t = html.escape(title)
    ld = '{"@context":"https://schema.org","@type":"Organization","name":"Kukuletta Organizasyon","sameAs":["%s"]}' % INSTAGRAM
    doc = f'''<!DOCTYPE html>
<html lang="tr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{t}</title>
<meta name="description" content="{html.escape(desc)}">
{robots}<meta name="theme-color" content="#fbf7f2">
<meta property="og:type" content="website"><meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="Kukuletta Organizasyon"><meta property="og:title" content="{t}"><meta property="og:description" content="{html.escape(desc)}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400;1,500&family=Jost:wght@300;400;500&display=swap">
{pre}<link rel="stylesheet" href="css/style.css">
<script type="application/ld+json">{ld}</script>
{extra_head}</head>
<body>
<a class="skip" href="#main">İçeriğe geç</a>
{header(cur or fn, over)}
<main id="main">
{body}
</main>
{footer()}
{extra_end}<script src="js/main.js" defer></script>
<script>document.getElementById('yr').textContent=new Date().getFullYear()</script>
</body>
</html>'''
    with open(os.path.join(ROOT, fn), "w", encoding="utf-8") as f: f.write(doc)
    print("✓", fn)

def cta_band(img_slug="teklif", title='Hayalinizdeki günü <em>birlikte</em> tasarlayalım', text="Tarihinizi ve fikrinizi paylaşın; size özel bir konsept önerisiyle dönelim."):
    return f'''<section class="cta"><div class="cta__bg">{img(img_slug,"","100vw")}</div>
  <div class="wrap rv"><span class="eyebrow eyebrow--c">Teklif alın</span><h2>{title}</h2><p>{text}</p>
  <div class="row"><a class="btn" href="iletisim.html#teklif"><span>Teklif talep et</span>{ico("arrow")}</a>
  <a class="btn btn--wa" href="{WA}" target="_blank" rel="noopener"><span>WhatsApp</span>{ico("wa")}</a></div></div></section>'''

def crumbs(*items):
    return '<div class="crumbs"><a href="index.html">Ana Sayfa</a>' + "".join(f'<span>/</span>{i}' for i in items) + '</div>'

# ==========================================================================
# ANA SAYFA
# ==========================================================================
def home():
    cards = ""
    for i, s in enumerate(SERVICES[:6]):
        cards += f'''<a class="card rv" style="--d:{(i%3)*.12}s" href="hizmet-{s["slug"]}.html">
      <div class="card__img">{img(s["img"], s["title"]+" örnek görseli", "(max-width:560px) 100vw,(max-width:900px) 50vw,33vw")}</div>
      <div class="card__body"><span class="card__no">0{i+1}</span><h3>{s["title"]}</h3><span class="card__more">Keşfet {ico("arrow")}</span></div></a>'''
    marq = "".join(f'<span>{s["short"]}</span><i>✦</i>' for s in SERVICES)
    mos = "".join(f'<a class="rv" href="galeri.html" aria-label="{t}">{img(sl,t+" örnek görseli","(max-width:760px) 50vw,40vw")}<span>{t}</span></a>' for sl,t,_,_ in [GALLERY[i] for i in (1,0,3,2,4,5)])
    insta = "".join(f'<a href="{INSTAGRAM}" target="_blank" rel="noopener" aria-label="Instagram\'da gör">{img(sl,"Instagram paylaşımı örneği","(max-width:860px) 50vw,18vw")}</a>' for sl in ("dogum-gunu","baby-shower","nisan","cocuk-parti"))
    body = f'''
<section class="hero">
  <div class="hero__bg">{img("hero","Kukuletta Organizasyon — zarif kemer dekorlu kutlama alanı","100vw",lazy=False)}</div>
  <div class="wrap hero__in">
    <span class="eyebrow rv">Kukuletta Organizasyon</span>
    <h1 class="rv" style="--d:.1s">Hayallerinizi <em>Unutulmaz</em> Anlara Dönüştürüyoruz.</h1>
    <p class="rv" style="--d:.2s">Doğum günü, nişan, söz, baby shower ve özel davetler için zarif, kişiye özel konseptler tasarlıyoruz.</p>
    <div class="hero__cta rv" style="--d:.3s"><a class="btn" href="iletisim.html#teklif"><span>Teklif Al</span>{ico("arrow")}</a><a class="btn btn--light" href="galeri.html"><span>Galeriyi Gör</span></a></div>
  </div>
  <span class="hero__scroll" aria-hidden="true">Kaydır</span>
</section>

<div class="band" aria-hidden="true"><div class="band__track">{marq}{marq}</div></div>

<section class="section">
  <div class="wrap split">
    <div class="split__media rv"><div class="arch">{img("hakkimizda","Kukuletta organizasyon dekoru","(max-width:860px) 80vw,40vw")}</div></div>
    <div class="split__txt rv" style="--d:.15s">
      <span class="eyebrow">Biz Kimiz</span>
      <h2 class="title">Detaylarda saklı <em>zarafet</em></h2>
      <p class="lead">Kukuletta Organizasyon; kutlamalarınızı yalnızca süslemekle kalmaz, size ve sevdiklerinize ait bir hikâyeye dönüştürür. Konseptten kuruluma, her aşamada sakin ve düzenli bir deneyim sunmayı hedefleriz.</p>
      <div class="facts"><div><b>7</b><span>Organizasyon türü</span></div><div><b>1:1</b><span>Kişiye özel tasarım</span></div><div><b>3</b><span>Adımda teslim</span></div></div>
      <a class="link" href="hakkimizda.html">Hakkımızda {ico("arrow")}</a>
    </div>
  </div>
</section>

<section class="section section--cream">
  <div class="wrap">
    <div class="sec-head center rv"><span class="eyebrow eyebrow--c">Organizasyonlarımız</span><h2 class="title">Her özel an için <em>ayrı bir hikâye</em></h2><p class="lead">Kutlamanızın türüne göre hazırladığımız konseptlerden bazıları.</p></div>
    <div class="cards">{cards}</div>
    <div class="more-row rv"><a class="link" href="hizmetler.html">Tüm hizmetleri gör {ico("arrow")}</a></div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head rv"><span class="eyebrow">Öne Çıkan Hizmetler</span><h2 class="title">Baştan sona <em>sizin için</em></h2></div>
    <div class="feats">
      <article class="feat rv"><span class="n">01</span>{ico("sparkle")}<h3>Konsept Tasarımı</h3><p>Hayalinizi renk, doku ve detaylarla somut bir tasarıma çeviriyoruz.</p></article>
      <article class="feat rv" style="--d:.12s"><span class="n">02</span>{ico("heart")}<h3>Dekor &amp; Styling</h3><p>Kemerlerden masa düzenine, çiçekten ışığa kadar bütüncül bir görsel dil kuruyoruz.</p></article>
      <article class="feat rv" style="--d:.24s"><span class="n">03</span>{ico("cal")}<h3>Planlama &amp; Koordinasyon</h3><p>Kurulumdan gün akışına, siz anın tadını çıkarırken biz detayları yönetiriz.</p></article>
    </div>
  </div>
</section>

<section class="section section--blush">
  <div class="wrap">
    <div class="sec-head center rv"><span class="eyebrow eyebrow--c">Süreç</span><h2 class="title">Nasıl <em>çalışıyoruz?</em></h2></div>
    <div class="steps">
      <div class="step rv"><h3>Tanışma</h3><p>Hayalinizi, tarihinizi ve beklentilerinizi dinliyoruz.</p></div>
      <div class="step rv" style="--d:.12s"><h3>Tasarım</h3><p>Size özel konsept ve dekor önerimizi hazırlıyoruz.</p></div>
      <div class="step rv" style="--d:.24s"><h3>Uygulama</h3><p>Kurulumu eksiksiz tamamlar, günün akışını sizin adınıza yönetiriz.</p></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="sec-head rv" style="display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap"><div><span class="eyebrow">Seçilmiş Anlar</span><h2 class="title">Bir bakışta <em>Kukuletta</em></h2></div><a class="link" href="galeri.html">Tüm galeri {ico("arrow")}</a></div>
    <div class="mosaic">{mos}</div>
  </div>
</section>

<section class="section section--cream">
  <div class="wrap insta">
    <div class="rv"><span class="eyebrow">Instagram</span><span class="handle">@kukulettaorganizasyon</span><p class="lead">Güncel organizasyonlarımızı ve ilham veren kareleri Instagram hesabımızda paylaşıyoruz.</p><a class="btn btn--ghost" href="{INSTAGRAM}" target="_blank" rel="noopener"><span>Takip Et</span>{ico("ig")}</a></div>
    <div class="insta__grid rv" style="--d:.15s">{insta}</div>
  </div>
</section>

{cta_band()}
'''
    page("index.html", "Kukuletta Organizasyon | Zarif Kutlama ve Özel Gün Organizasyonları",
         "Kukuletta Organizasyon: doğum günü, nişan, söz, baby shower, evlilik teklifi ve çocuk konsept partileri için zarif, kişiye özel organizasyonlar. Teklif alın.",
         body, over=True, preload="hero")

# ==========================================================================
# HAKKIMIZDA
# ==========================================================================
def about():
    body = f'''
<section class="page-hero"><div class="wrap">{crumbs("Hakkımızda")}<span class="eyebrow eyebrow--c">Hakkımızda</span>
  <h1>Zarafet, <em>hikâyenizle</em> başlar</h1><p class="lead">Kukuletta Organizasyon; kutlamalarınızı size özel, huzurlu ve estetik bir deneyime dönüştürür.</p></div></section>

<section class="section"><div class="wrap split split--rev">
  <div class="split__media rv"><div class="arch">{img("hakkimizda","Kukuletta Organizasyon dekor örneği","(max-width:860px) 80vw,40vw")}</div></div>
  <div class="split__txt rv" style="--d:.15s"><span class="eyebrow">Marka</span><h2 class="title">Kukuletta <em>Organizasyon</em></h2>
    <p class="lead">Doğum günü, nişan, söz, baby shower ve özel davetler için konsept odaklı organizasyonlar hazırlıyoruz.</p>
    <p>Her kutlama kendi hikâyesini taşır. Biz de o hikâyeyi dinler, renklere, dokulara ve detaylara dönüştürürüz. Amacımız, davetlilerin ilk bakışta fark ettiği bir uyum ve sizin sakin geçirdiğiniz bir gün.</p>
    <p class="sign">Kukuletta Ekibi</p></div>
</div></section>

<section class="section section--cream"><div class="wrap">
  <div class="sec-head center rv"><span class="eyebrow eyebrow--c">Anlayışımız</span><h2 class="title">Üç temel <em>ilke</em></h2></div>
  <div class="values">
    <article class="value rv">{ico("sparkle")}<h3>Organizasyon Anlayışı</h3><p>Her organizasyonu bir bütün olarak, plan ve akışıyla birlikte düşünürüz.</p></article>
    <article class="value rv" style="--d:.12s">{ico("gem")}<h3>Tasarım Yaklaşımı</h3><p>Sade, zarif ve tutarlı bir görsel dil; fotoğrafta da gerçekte de iyi görünen detaylar.</p></article>
    <article class="value rv" style="--d:.24s">{ico("smile")}<h3>Müşteri Memnuniyeti</h3><p>Açık iletişim, zamanında teslim ve sevdiklerinizle geçireceğiniz huzurlu bir gün.</p></article>
  </div></div></section>

<section class="section"><div class="wrap"><blockquote class="quote rv">Güzel bir organizasyon, fark edilmeyen detayların toplamıdır.</blockquote>
  <div class="locked rv"><div class="locked__in" aria-hidden="true"><div></div><div></div><div></div></div>
  <div class="locked__msg">{ico("lock","ico")}<b>Marka hikâyemiz ve ekibimiz</b><span>Tam sürümde işletmenizin gerçek hikâyesi, ekibi ve çalışma biçimi bu alanda yer alır.</span><a class="btn btn--ghost" href="iletisim.html#teklif"><span>Tam sürümü konuşalım</span></a></div></div></div></section>
{cta_band("teklif")}'''
    page("hakkimizda.html","Hakkımızda | Kukuletta Organizasyon","Kukuletta Organizasyon'un organizasyon anlayışı, tasarım yaklaşımı ve müşteri memnuniyeti odaklı çalışma biçimi.", body)

# ==========================================================================
# HİZMETLER + DETAYLAR
# ==========================================================================
def services():
    rows = ""
    for i, s in enumerate(SERVICES):
        rows += f'''<a class="row rv" href="hizmet-{s["slug"]}.html"><span class="no">0{i+1}</span><h3>{s["title"]}</h3><p>{s["desc"]}</p><span class="go">{ico("arrow")}</span><span class="row__img">{img(s["img"],"","170px")}</span></a>'''
    body = f'''
<section class="page-hero"><div class="wrap">{crumbs("Hizmetlerimiz")}<span class="eyebrow eyebrow--c">Hizmetlerimiz</span>
  <h1>Her kutlama için <em>özel bir tasarım</em></h1><p class="lead">Yedi farklı organizasyon türü; hepsinde aynı titizlik, aynı zarafet.</p></div></section>
<section class="section"><div class="wrap"><div class="rows">{rows}</div>
  <div class="note rv"><b>Başka bir hayaliniz mi var?</b>Listede olmayan özel davetler için de konsept geliştiriyoruz. <a class="link" style="margin-left:6px" href="iletisim.html#teklif">Bize yazın</a></div></div></section>
{cta_band("hero")}'''
    page("hizmetler.html","Hizmetlerimiz | Kukuletta Organizasyon","Doğum günü, nişan, söz ve isteme, baby shower, evlilik teklifi, çocuk konsept partileri ve özel davet organizasyonları.", body, cur="hizmetler.html")

def detail(s):
    pts = "".join(f'<li>{ico("check")}<span>{p}</span></li>' for p in s["points"])
    others = "".join(
        f'<a href="hizmet-{o["slug"]}.html" class="rv"><div class="arch">{img(o["img"], o["title"] + " örnek görseli", "(max-width:860px) 45vw,22vw")}</div><h3>{o["short"]}</h3></a>'
        for o in [x for x in SERVICES if x["slug"] != s["slug"]][:4])
    extra = f'<p>{s["body"]}</p>'
    body = f'''
<section class="dhero">
  <div class="dhero__txt">{crumbs('<a href="hizmetler.html">Hizmetlerimiz</a>', s["short"])}<span class="eyebrow">{s["short"]}</span>
    <h1>{s["title"].split()[0]} <em>{" ".join(s["title"].split()[1:]) or ""}</em></h1>
    <p class="lead">{s["tag"]} {s["desc"]}</p>
    <div style="margin-top:30px;display:flex;gap:14px;flex-wrap:wrap"><a class="btn" href="iletisim.html#teklif"><span>Teklif Al</span>{ico("arrow")}</a><a class="btn btn--ghost" href="{WA}" target="_blank" rel="noopener"><span>WhatsApp</span>{ico("wa")}</a></div></div>
  <div class="dhero__img">{img(s["img"],s["title"]+" örnek görseli","(max-width:860px) 100vw,50vw",lazy=False)}</div>
</section>
<section class="section"><div class="wrap split">
  <div class="rv"><span class="eyebrow">Neler Sunuyoruz</span><h2 class="title" style="margin:18px 0 22px">Kapsam ve <em>yaklaşım</em></h2>{extra}<ul class="ticks">{pts}</ul></div>
  <div class="rv" style="--d:.15s"><div class="locked" style="margin:0"><div class="locked__in" aria-hidden="true"><div></div><div></div><div></div><div></div><div></div><div></div></div>
    <div class="locked__msg">{ico("lock")}<b>Detaylı içerik tam sürümde</b><span>Konsept örnekleri, süreç ayrıntıları ve bu hizmete özel galeri tam sürümde yer alır.</span><a class="btn btn--ghost" href="iletisim.html#teklif"><span>Bilgi al</span></a></div></div></div>
</div></section>
<section class="section section--cream"><div class="wrap"><div class="sec-head center rv"><span class="eyebrow eyebrow--c">Keşfedin</span><h2 class="title">Diğer <em>organizasyonlar</em></h2></div><div class="others">{others}</div></div></section>
{cta_band("teklif")}'''
    page(f'hizmet-{s["slug"]}.html', f'{s["title"]} | Kukuletta Organizasyon', f'{s["title"]}: {s["desc"]}', body, cur="hizmetler.html")

# ==========================================================================
# GALERİ
# ==========================================================================
def gallery():
    filt = "".join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if k=="all" else "false"}">{v}</button>' for k,v in FILTERS)
    items = ""
    for sl, t, c, cat in GALLERY:
        items += f'''<button type="button" class="g" data-cat="{cat}" aria-label="{t} — büyüt">{img(sl, t+" — "+c+" örnek görseli", "(max-width:900px) 50vw,33vw", full=True)}<span class="cap"><b>{t}</b><small>{c}</small></span></button>'''
    lb = f'''<div class="lb" role="dialog" aria-modal="true" aria-label="Fotoğraf görüntüleyici" aria-hidden="true">
  <div class="lb__bar"><span class="lb__count"></span><button class="lb__close" type="button" aria-label="Kapat">{ico("close")}</button></div>
  <div class="lb__stage"><img alt=""></div><div class="lb__cap"></div>
  <button class="lb__nav lb__prev" type="button" aria-label="Önceki">{ico("prev")}</button><button class="lb__nav lb__next" type="button" aria-label="Sonraki">{ico("next")}</button></div>'''
    body = f'''
<section class="page-hero"><div class="wrap">{crumbs("Galeri")}<span class="eyebrow eyebrow--c">Galeri</span>
  <h1>Kareler, <em>anlar</em>, detaylar</h1><p class="lead">Seçilmiş organizasyonlardan küçük bir kesit.</p></div></section>
<section class="section" style="padding-top:20px"><div class="wrap">
  <div class="filters" role="group" aria-label="Galeri filtreleri">{filt}</div>
  <div class="masonry">{items}</div>
  <div class="note rv"><b>Galerinin devamı tam sürümde</b>Tam sürümde tüm organizasyonlarınız kategorilere ayrılmış, büyük boy fotoğraflarla yer alır.
    <div style="margin-top:18px"><a class="link" href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram'da daha fazlası {ico("arrow")}</a></div></div>
</div></section>
{cta_band("hero")}'''
    page("galeri.html","Galeri | Kukuletta Organizasyon","Kukuletta Organizasyon'un doğum günü, nişan, baby shower ve özel davet organizasyonlarından seçilmiş kareler.", body, extra_end=lb)

# ==========================================================================
# İLETİŞİM
# ==========================================================================
def contact():
    phone_box = (f'<a class="cbox" href="tel:{PHONE}">{ico("phone")}<div><small>Telefon</small><span>{PHONE_TXT}</span></div></a>' if PHONE else
                 f'<div class="cbox">{ico("phone")}<div><small>Telefon</small><span>Numara eklenecek</span><br><em>Google işletme kaydından doğrulanınca yayınlanır</em></div></div>')
    opts = "".join(f'<option>{s["short"]}</option>' for s in SERVICES) + "<option>Diğer</option>"
    body = f'''
<section class="page-hero"><div class="wrap">{crumbs("İletişim")}<span class="eyebrow eyebrow--c">İletişim</span>
  <h1>Hayalinizi <em>dinleyelim</em></h1><p class="lead">Tarihinizi ve fikrinizi paylaşın; size en kısa sürede dönüş yapalım.</p></div></section>
<section class="section" style="padding-top:30px"><div class="wrap contact">
  <div class="rv"><div class="cinfo">
    <a class="cbox" href="{WA}" target="_blank" rel="noopener">{ico("wa")}<div><small>WhatsApp</small><span>Hemen yazın</span></div></a>
    <a class="cbox" href="{INSTAGRAM}" target="_blank" rel="noopener">{ico("ig")}<div><small>Instagram</small><span>@kukulettaorganizasyon</span></div></a>
    {phone_box}
  </div>
  <div class="map"><div><div class="pin">{ico("pin")}</div><b>Konum</b><p>Adres, Google işletme kaydından doğrulandıktan sonra harita burada yer alacak.</p>
    <a class="btn btn--ghost" href="{GOOGLE_BIZ}" target="_blank" rel="noopener"><span>Google'da aç</span>{ico("arrow")}</a></div></div></div>
  <div class="form rv" id="teklif" style="--d:.15s">
    <form id="teklif-form" novalidate>
      <h2>Teklif Talep Formu</h2><p>Birkaç bilgiyle başlayalım; detayları birlikte netleştiririz.</p>
      <div class="fgrid">
        <div class="f"><label for="ad">Ad Soyad</label><input id="ad" name="ad" autocomplete="name" required><span class="err">Lütfen adınızı yazın.</span></div>
        <div class="f"><label for="tel">Telefon</label><input id="tel" name="tel" type="tel" inputmode="tel" autocomplete="tel" required><span class="err">Geçerli bir telefon numarası girin.</span></div>
        <div class="f"><label for="tur">Organizasyon Türü</label><select id="tur" name="tur" required><option value="">Seçiniz</option>{opts}</select><span class="err">Lütfen bir tür seçin.</span></div>
        <div class="f"><label for="tarih">Tarih</label><input id="tarih" name="tarih" type="date"></div>
        <div class="f f--full"><label for="not">Hayalinizi Anlatın</label><textarea id="not" name="not" rows="4" placeholder="Konsept, kişi sayısı, mekân…"></textarea></div>
      </div>
      <button class="btn" type="submit"><span>Teklif Talep Et</span>{ico("arrow")}</button>
      <p class="fnote">Bu form demo amaçlıdır; gönderilen bilgi kaydedilmez.</p>
    </form>
    <div class="ok" id="teklif-ok" role="status">{ico("check")}<h3>Talebiniz alındı</h3><p>Demo formu başarıyla çalıştı. Tam sürümde talebiniz doğrudan size ulaşır.</p></div>
  </div>
</div></section>'''
    page("iletisim.html","İletişim ve Teklif | Kukuletta Organizasyon","Kukuletta Organizasyon ile WhatsApp, Instagram veya teklif formu üzerinden iletişime geçin.", body)

if __name__ == "__main__":
    home(); about(); services(); gallery(); contact()
    for s in SERVICES: detail(s)
    with open(os.path.join(ROOT, "assets", "sprite.svg"), "w") as f: f.write(SPRITE)
    with open(os.path.join(ROOT, "assets", "favicon.svg"), "w") as f:
        f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#fbf7f2"/><text x="32" y="45" text-anchor="middle" font-family="Georgia,serif" font-style="italic" font-size="40" fill="#b8935a">K</text></svg>')
