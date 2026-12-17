"""PDF üretir. Logonuzu docs/img/logo.png (veya .svg/.jpg) olarak koyup tekrar çalıştırın:  python3 docs/build_pdf.py"""
import os, glob, subprocess
D = os.path.dirname(os.path.abspath(__file__))
lg = next(iter(glob.glob(D + "/img/logo.*")), None)
LOGO = f'<img class="own" src="img/{os.path.basename(lg)}" alt="Logo">' if lg else ""
K = '<div class="logo"><b>Kukuletta</b><small>Organizasyon</small></div>'
def hd(): return f'<div class="hd">{K}<div>{LOGO}</div></div>'
ITEMS = [
 ("Ana Sayfa", ["Gerçek organizasyon fotoğraflarıyla hero ve öne çıkan bölümler","Müşteri yorumları bölümü","Referanslar bölümü"]),
 ("Hakkımızda", ["Marka hikâyesi","Ekip tanıtımı","Çalışma biçimi ve organizasyon anlayışı"]),
 ("Hizmetlerimiz", ["7 hizmetin tamamı için detaylı içerik","Örnek konseptler","Her hizmete özel fotoğraf galerisi"]),
 ("Galeri", ["Tüm organizasyonların kategorilere ayrılmış büyük boy fotoğrafları","Yeni fotoğraf ekleme kolaylığı"]),
 ("İletişim", ["Çalışan teklif talep formu ve bildirimler","Google Harita ve doğrulanmış adres"]),
 ("Ek Sayfalar", ["Sıkça sorulan sorular","Müşteri yorumları sayfası"]),
 ("Teknik Altyapı", ["Arama motoru (SEO) ayarları ve Google'da yayına açma","Kendi alan adınızla yayın ve SSL","Ziyaretçi istatistikleri"]),
]
rows = "".join(f'<div class="it"><h3>{t}</h3><ul>{"".join(f"<li>{x}</li>" for x in l)}</ul></div>' for t,l in ITEMS)
html = f'''<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8"><title>Kukuletta Organizasyon — Tam Sürümde Geliştirilecekler</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400;1,500&family=Jost:wght@300;400;500&display=swap">
<style>
@page{{size:A4;margin:0}}
:root{{--ivory:#fbf7f2;--champ:#e8d9bd;--gold:#b8935a;--gold-d:#9a7843;--brown:#3a2a22;--b2:#6b5649;--line:rgba(58,42,34,.16)}}
*{{box-sizing:border-box}}html{{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
body{{margin:0;font:300 10.5pt/1.6 Jost,Arial,sans-serif;color:var(--brown)}}
h1,h2,h3{{font-family:"Cormorant Garamond",Georgia,serif;font-weight:400;margin:0;line-height:1.1}}em{{font-style:italic;color:var(--gold-d)}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:var(--ivory);padding:34mm 20mm 20mm}}.page:last-child{{page-break-after:auto}}
.hd{{position:absolute;left:20mm;right:20mm;top:11mm;display:flex;justify-content:space-between;align-items:center;border-bottom:.3mm solid var(--line);padding-bottom:3.5mm;min-height:15mm}}
.own{{height:11mm;width:auto;display:block}}
.logo{{display:inline-flex;flex-direction:column;align-items:center;line-height:1}}
.logo b{{font:italic 500 19pt/1 "Cormorant Garamond",serif}}.logo small{{font:400 5.2pt/1 Jost;letter-spacing:.5em;text-transform:uppercase;margin-top:1.6mm;margin-right:-.5em;opacity:.8}}
.cover{{background:linear-gradient(160deg,#f6e7e1,#f4ece2 55%,#e8d9bd);display:flex;flex-direction:column;justify-content:center;padding:0 24mm}}
.cover .logos{{position:absolute;top:26mm;left:24mm;right:24mm;display:flex;justify-content:space-between;align-items:center}}
.cover .logo b{{font-size:38pt}}.cover .logo small{{font-size:8pt;margin-top:3mm}}.cover .own{{height:20mm}}
.cover h1{{font:300 40pt/1.05 "Cormorant Garamond",serif}}
.arc{{position:absolute;right:-30mm;bottom:-40mm;width:150mm;height:200mm;border:.5mm solid var(--gold);border-radius:75mm 75mm 0 0;opacity:.5}}.arc2{{right:-18mm;width:126mm;height:176mm;border-radius:63mm 63mm 0 0;opacity:.35}}
h2{{font-size:26pt;margin:0 0 8mm}}
.list{{display:grid;grid-template-columns:1fr 1fr;gap:6mm 8mm}}
.it{{background:#fff;border:.3mm solid var(--line);border-radius:3mm;padding:5mm 6mm}}.it h3{{font-size:15pt;margin-bottom:2mm}}
.it ul{{margin:0;padding:0;list-style:none}}.it li{{position:relative;padding:1.2mm 0 1.2mm 6mm;color:var(--b2);font-size:9.8pt}}.it li:before{{content:"✦";position:absolute;left:0;top:2.2mm;color:var(--gold);font-size:7pt}}
</style></head><body>
<section class="page cover"><div class="arc"></div><div class="arc arc2"></div>
<div class="logos">{K}<div>{LOGO}</div></div>
<h1>Tam Sürümde<br><em>Geliştirilecekler</em></h1></section>
<section class="page">{hd()}<h2>Geliştirilecek <em>maddeler</em></h2><div class="list">{rows}</div></section>
</body></html>'''
open(D + "/teklif.html", "w", encoding="utf-8").write(html)
js = f'''const {{ chromium }} = require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://{D}/teklif.html',{{waitUntil:'networkidle'}});await p.waitForTimeout(800);
await p.pdf({{path:'{D}/Kukuletta-Gelistirilecekler.pdf',preferCSSPageSize:true,printBackground:true}});await b.close();}})();'''
open("/tmp/claude-0/s/209823381121/scratchpad/pdf.js", "w").write(js)
subprocess.run(["node", "/tmp/claude-0/s/209823381121/scratchpad/pdf.js"], check=True)
print("logo:", lg or "YOK")
