#!/usr/bin/env python3
"""getvisa365.com static site generator. Run: GV_EMAIL=... python3 build.py  -> writes into ../site"""
import json, os, re, html, math
from pathlib import Path
from content import PAGES, HOME, FAQ_HOME
from blog import POSTS

ROOT = Path(__file__).resolve().parent.parent / "site"
DOMAIN = "https://getvisa365.com"
PHONE_DISPLAY = "0538 057 06 23"
PHONE_TEL = "+905380570623"
WA = "905380570623"
EMAIL = os.environ.get("GV_EMAIL", "")  # contact e-mail comes from the environment
ADDRESS_LINE = "Ritim İstanbul, Cevizli Mah. Tansel Cad. No:64-68"
ADDRESS_CITY = "Maltepe / İstanbul"
HOURS = "Pazartesi – Cumartesi: 09:00 – 18:00"
MAP = "https://www.google.com/maps?q=Ritim+%C4%B0stanbul+Cevizli+Maltepe+%C4%B0stanbul&output=embed"

I = {
 "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
 "mail": '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
 "pin": '<path d="M20 10c0 6-8 12-8 12S4 16 4 10a8 8 0 0 1 16 0z"/><circle cx="12" cy="10" r="3"/>',
 "clock": '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
 "check": '<path d="M20 6 9 17l-5-5"/>',
 "arrow": '<path d="M5 12h14M12 5l7 7-7 7"/>',
 "chev": '<path d="m6 9 6 6 6-6"/>',
 "plane": '<path d="M17.8 19.2 16 11l3.5-3.5C21 6 21.5 4 21 3c-1-.5-3 0-4.5 1.5L13 8 4.8 6.2c-.5-.1-.9.1-1.1.5l-.3.5c-.2.5-.1 1 .3 1.3L9 12l-2 3H4l-1 1 3 2 2 3 1-1v-3l3-2 3.5 5.3c.3.4.8.5 1.3.3l.5-.2c.4-.3.6-.7.5-1.2z"/>',
 "brief": '<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/>',
 "family": '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
 "cap": '<path d="M22 10 12 5 2 10l10 5 10-5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/>',
 "refresh": '<path d="M3 12a9 9 0 0 1 15-6.7L21 8"/><path d="M21 3v5h-5"/><path d="M21 12a9 9 0 0 1-15 6.7L3 16"/><path d="M8 16H3v5"/>',
 "shield": '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>',
 "doc": '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M16 13H8M16 17H8M10 9H8"/>',
 "cal": '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "user": '<path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/>',
 "chat": '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/>',
 "eye": '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7z"/><circle cx="12" cy="12" r="3"/>',
 "lock": '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
 "menu": '<path d="M3 6h18M3 12h18M3 18h18"/>',
}
def ico(name, cls="ico", size=None):
    s = f' width="{size}" height="{size}"' if size else ""
    return f'<svg class="{cls}"{s} viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{I[name]}</svg>'

WA_SVG = '<svg viewBox="0 0 32 32" fill="currentColor" aria-hidden="true"><path d="M16 3C9 3 3.3 8.6 3.3 15.6c0 2.2.6 4.4 1.7 6.3L3.2 29l7.3-1.9c1.8 1 3.9 1.5 6 1.5 7 0 12.7-5.7 12.7-12.6C29.2 8.6 23 3 16 3zm0 23.2c-1.9 0-3.8-.5-5.4-1.5l-.4-.2-4.3 1.1 1.2-4.2-.3-.4a10.4 10.4 0 0 1-1.6-5.6C5.2 9.8 10 5.1 16 5.1s10.9 4.7 10.9 10.5S22 26.2 16 26.2zm5.9-7.8c-.3-.2-1.9-1-2.2-1-.3-.1-.5-.2-.7.2l-1 1.2c-.2.2-.4.2-.7.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6.3-.5v-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.4 1.4.6 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5l-.6-.3z"/></svg>'

_us_stripes = "".join(f'<rect y="{i*80/13:.2f}" width="60" height="{40/13:.2f}" fill="#B22234"/>' for i in range(7))
_us_stars = "".join(f'<circle cx="{2.6+x*5.1+(2.55 if y%2 else 0):.1f}" cy="{2.4+y*4.1:.1f}" r=".85" fill="#fff"/>' for y in range(5) for x in range(5 if y%2==0 else 4))
_eu_stars = "".join(f'<circle cx="{30+11*math.sin(i*math.pi/6):.2f}" cy="{20-11*math.cos(i*math.pi/6):.2f}" r="1.6" fill="#FC0"/>' for i in range(12))
FLAGS = {
 "uk": '<svg class="flag" viewBox="0 0 60 40" aria-hidden="true"><rect width="60" height="40" fill="#012169"/><path d="M0 0l60 40M60 0L0 40" stroke="#fff" stroke-width="8"/><path d="M0 0l60 40M60 0L0 40" stroke="#C8102E" stroke-width="3"/><path d="M30 0v40M0 20h60" stroke="#fff" stroke-width="12"/><path d="M30 0v40M0 20h60" stroke="#C8102E" stroke-width="7"/></svg>',
 "us": f'<svg class="flag" viewBox="0 0 60 40" aria-hidden="true"><rect width="60" height="40" fill="#fff"/>{_us_stripes}<rect width="26" height="21.5" fill="#3C3B6E"/>{_us_stars}</svg>',
 "eu": f'<svg class="flag" viewBox="0 0 60 40" aria-hidden="true"><rect width="60" height="40" fill="#003399"/>{_eu_stars}</svg>',
}

def logo_svg(white=False):
    t = "#fff" if white else "#0B2545"; g = "#E0BC45" if white else "#C9A227"
    circle = "#fff" if white else "#0B2545"; lines = "#0B2545" if white else "#fff"
    return (f'<svg viewBox="0 0 236 64" role="img" aria-label="getvisa365 vize danışmanlık">'
            f'<g transform="translate(32 32)"><circle r="22" fill="{circle}"/>'
            f'<g fill="none" stroke="{lines}" stroke-width="1.6"><circle r="13"/><ellipse rx="6" ry="13"/><path d="M-13 0H13M-11.3 -6.5H11.3M-11.3 6.5H11.3"/></g>'
            f'<path d="M-27 9A28 28 0 0 0 24 15" fill="none" stroke="{g}" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M18 -24l10 3-7 7z" fill="{g}"/>'
            f'<path d="M-26 -12A28 28 0 0 1 19 -21" fill="none" stroke="{g}" stroke-width="3" stroke-linecap="round"/></g>'
            f'<text x="68" y="41" font-family="Inter,Segoe UI,Arial,sans-serif" font-size="29" font-weight="800" letter-spacing="-.5" fill="{t}">getvisa<tspan fill="{g}">365</tspan></text></svg>')

COUNTRY_LINKS = [("ingiltere-vizesi/","İngiltere Vizesi"),("amerika-vizesi/","Amerika (ABD) Vizesi"),("schengen-vizesi/","Schengen / Avrupa Vizesi")]
TYPE_LINKS = [("turistik-vize/","Turistik Vize"),("is-vizesi/","İş (Ticari) Vizesi"),("aile-birlesimi-vizesi/","Aile Birleşimi Vizesi"),("ogrenci-vizesi/","Öğrenci Vizesi"),("vize-reddi-sonrasi-basvuru/","Vize Reddi Sonrası Başvuru")]

def nav(p, cur):
    def a(slug, label):
        c = ' aria-current="page"' if slug == cur else ""
        return f'<a href="{p}{slug}"{c}>{label}</a>'
    countries = "".join(f'<a href="{p}{s}">{n}</a>' for s, n in COUNTRY_LINKS)
    types = "".join(f'<a href="{p}{s}">{n}</a>' for s, n in TYPE_LINKS)
    return f'''<nav class="nav" id="nav" aria-label="Ana menü">
  {a("", "Ana Sayfa")}
  <div class="dd"><button type="button" aria-haspopup="true">Ülkeler {ico("chev")}</button><div class="dd-menu">{countries}</div></div>
  <div class="dd"><button type="button" aria-haspopup="true">Vize Türleri {ico("chev")}</button><div class="dd-menu">{types}</div></div>
  {a("hakkimizda/", "Hakkımızda")}
  {a("sikca-sorulan-sorular/", "SSS")}
  {a("blog/", "Blog")}
  {a("iletisim/", "İletişim")}
  <a class="btn btn-gold" href="{p}iletisim/#basvuru" style="margin-left:8px">Ücretsiz Ön Görüşme</a>
</nav>'''

def header(p, cur):
    return f'''<a class="skip" href="#main">İçeriğe geç</a>
<div class="topbar"><div class="wrap">
  <div class="tb-left">
    <a href="tel:{PHONE_TEL}">{ico("phone")}{PHONE_DISPLAY}</a>
    {f'<a href="mailto:{EMAIL}" class="hide-sm">{ico("mail")}{EMAIL}</a>' if EMAIL else f'<a href="https://wa.me/{WA}" class="hide-sm" target="_blank" rel="noopener">{ico("chat")}WhatsApp</a>'}
  </div>
  <span class="hide-sm">{ico("clock")}{HOURS}</span>
</div></div>
<header class="header"><div class="wrap">
  <a class="brand" href="{p}" aria-label="getvisa365 ana sayfa">{logo_svg()}</a>
  {nav(p, cur)}
  <button class="menu-btn" type="button" aria-label="Menüyü aç" aria-controls="nav" aria-expanded="false">{ico("menu","")}</button>
</div></header>'''

DISCLAIMER = "getvisa365 bağımsız bir vize danışmanlık firmasıdır; herhangi bir büyükelçilik, konsolosluk veya resmi vize başvuru merkezinin temsilcisi değildir. Vize kararı yalnızca ilgili ülke makamlarına aittir."

def footer(p):
    li = lambda items: "".join(f'<li><a href="{p}{s}">{n}</a></li>' for s, n in items)
    return f'''<div class="disclaimer"><div class="wrap">{DISCLAIMER}</div></div>
<footer class="footer"><div class="wrap">
  <div class="cols">
    <div>
      <a class="brand" href="{p}" aria-label="getvisa365 ana sayfa">{logo_svg(True)}</a>
      <p>İngiltere, Amerika ve Avrupa vizelerinde evrak hazırlığından randevuya kadar her adımda yanınızda olan profesyonel vize danışmanlık hizmeti.</p>
    </div>
    <div><h4>Ülkeler</h4><ul>{li(COUNTRY_LINKS)}</ul>
      <h4 style="margin-top:22px">Kurumsal</h4><ul>{li([("hakkimizda/","Hakkımızda"),("sikca-sorulan-sorular/","Sıkça Sorulan Sorular"),("blog/","Blog"),("iletisim/","İletişim")])}</ul></div>
    <div><h4>Vize Türleri</h4><ul>{li(TYPE_LINKS)}</ul></div>
    <div class="contact"><h4>İletişim</h4><ul>
      <li>{ico("phone")}<a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a></li>
      {f'<li>{ico("mail")}<a href="mailto:{EMAIL}">{EMAIL}</a></li>' if EMAIL else f'<li>{ico("chat")}<a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></li>'}
      <li>{ico("pin")}<span>{ADDRESS_LINE}<br>{ADDRESS_CITY}</span></li>
      <li>{ico("clock")}<span>{HOURS}</span></li>
    </ul></div>
  </div>
  <div class="bottom">
    <span>© <span data-year>2026</span> getvisa365. Tüm hakları saklıdır.</span>
    <span><a href="{p}kvkk-aydinlatma-metni/">KVKK Aydınlatma Metni</a> &nbsp;·&nbsp; <a href="{p}cerez-politikasi/">Çerez Politikası</a></span>
  </div>
</div></footer>
<a class="wa-float" href="https://wa.me/{WA}?text=Merhaba%2C%20vize%20ba%C5%9Fvurusu%20hakk%C4%B1nda%20bilgi%20almak%20istiyorum." target="_blank" rel="noopener" aria-label="WhatsApp ile yazın">{WA_SVG}</a>
<script src="{p}assets/js/main.js?v=3" defer></script>
<!-- Cloudflare Web Analytics (owner devices can opt out with ?sayma, re-enable with ?say) --><script>(function(){{var K='gv_nocount',q=location.search,o=false,m='';try{{if(/[?&]sayma(=|&|$)/.test(q)){{localStorage.setItem(K,'1');m='Bu cihazdan yapılan ziyaretler artık ziyaretçi sayacına eklenmeyecek.'}}else if(/[?&]say(=|&|$)/.test(q)){{localStorage.removeItem(K);m='Bu cihazdan yapılan ziyaretler yeniden sayılacak.'}}o=localStorage.getItem(K)==='1'}}catch(e){{}}if(m){{var d=document.createElement('div');d.id='gv-note';d.textContent='✓ '+m;d.style.cssText='position:fixed;left:50%;top:20px;transform:translateX(-50%);z-index:999;background:#0B2545;color:#fff;padding:14px 20px;border-radius:12px;font:600 15px Inter,Arial,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25);max-width:90%;text-align:center';document.body.appendChild(d);setTimeout(function(){{d.remove()}},6000)}}if(o)return;var t=document.createElement('script');t.type='module';t.src='https://static.cloudflareinsights.com/beacon.min.js';t.setAttribute('data-cf-beacon','{{"token": "8578ab94956a42eaa4a4c7b19147ad50"}}');document.body.appendChild(t)}})()</script><!-- End Cloudflare Web Analytics -->'''

VISA_OPTIONS = ["İngiltere – Turistik / Ziyaret","İngiltere – İş / Ticari","İngiltere – Aile / Eş","İngiltere – Öğrenci",
                "Amerika – B1/B2 Turistik / İş","Amerika – Öğrenci (F/J)","Amerika – Göçmen / Aile",
                "Schengen – Turistik","Schengen – İş / Ticari","Avrupa – Aile Birleşimi","Avrupa – Öğrenci / Ulusal Vize",
                "Vize reddi sonrası yeniden başvuru","Diğer / Emin değilim"]

def lead_form(p, preselect=None, compact=False):
    n = "c" if compact else "f"
    opts = "".join(f'<option{" selected" if o==preselect else ""}>{o}</option>' for o in VISA_OPTIONS)
    mail = "" if compact else f'<div><label for="mail-{n}">E-posta</label><input id="mail-{n}" name="E-posta" type="email" autocomplete="email"></div>'
    msg = "" if compact else f'<div><label for="msg-{n}">Mesajınız (isteğe bağlı)</label><textarea id="msg-{n}" name="Mesaj" placeholder="Seyahat tarihiniz, amacınız, daha önce vize alıp almadığınız..."></textarea></div>'
    return f'''<form class="form" data-lead>
  <div class="row">
    <div><label for="name-{n}">Ad Soyad *</label><input id="name-{n}" name="Ad Soyad" required autocomplete="name"></div>
    <div><label for="tel-{n}">Telefon *</label><input id="tel-{n}" name="Telefon" type="tel" required autocomplete="tel" placeholder="05xx xxx xx xx"></div>
  </div>
  {mail}
  <div><label for="type-{n}">Hangi vize? *</label><select id="type-{n}" name="Vize türü" required><option value="" disabled{"" if preselect else " selected"}>Seçiniz</option>{opts}</select></div>
  {msg}
  <div class="hp" aria-hidden="true"><input name="_honey" tabindex="-1" autocomplete="off"></div>
  <label class="consent"><input type="checkbox" name="KVKK onayı" value="Onaylandı" required> <span><a href="{p}kvkk-aydinlatma-metni/" target="_blank">KVKK Aydınlatma Metni</a>'ni okudum; başvurumun değerlendirilmesi ve benimle iletişime geçilmesi amacıyla bilgilerimin işlenmesini kabul ediyorum.</span></label>
  <button class="btn btn-gold" type="submit">Ücretsiz Ön Değerlendirme İste</button>
  <div class="form-msg" role="status" aria-live="polite"></div>
</form>'''

def org_schema():
    return {
      "@context": "https://schema.org", "@type": "ProfessionalService", "@id": DOMAIN + "/#firma",
      "name": "getvisa365",
      "description": "İngiltere, Amerika ve Schengen (Avrupa) vizeleri için profesyonel vize danışmanlık hizmeti: turistik, iş, aile birleşimi ve öğrenci vizeleri.",
      "url": DOMAIN + "/", "logo": DOMAIN + "/assets/img/logo.png", "image": DOMAIN + "/assets/img/og-image.png",
      "telephone": PHONE_TEL, **({"email": EMAIL} if EMAIL else {}), "priceRange": "₺₺",
      "address": {"@type": "PostalAddress","streetAddress": "Ritim İstanbul, Cevizli Mah. Tansel Cad. No:64-68","addressLocality": "Maltepe","addressRegion": "İstanbul","postalCode": "34846","addressCountry": "TR"},
      "areaServed": {"@type": "Country", "name": "Türkiye"},
      "openingHoursSpecification": [{"@type": "OpeningHoursSpecification","dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens": "09:00","closes": "18:00"}],
    }

# Content-Security-Policy. The sha256 hash belongs to the inline Cloudflare
# visitor-counter script in footer(); if that script changes, update the hash.
CSP = ("default-src 'self'; "
       "script-src 'self' 'sha256-sOxHAai9ip2FfW99hhuEB1snCyNnreMaGInMN7Hw41s=' https://static.cloudflareinsights.com; "
       "connect-src 'self' https://api.web3forms.com https://cloudflareinsights.com; "
       "style-src 'self' 'unsafe-inline'; "
       "img-src 'self' data:; "
       "font-src 'self'; "
       "frame-src https://www.google.com https://maps.google.com; "
       "object-src 'none'; base-uri 'self'; form-action 'self'; upgrade-insecure-requests")

def page(slug, title, desc, body, schemas=(), robots="index,follow"):
    depth = slug.count("/")
    p = "/" if slug == "404.html" else "../" * depth
    url = DOMAIN + "/" + slug
    sch = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in [org_schema(), *schemas])
    return f'''<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="{CSP}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:site_name" content="getvisa365">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/img/og-image.png">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0B2545">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
<link rel="icon" href="{p}favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/inter-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css?v=3">
{sch}
</head>
<body>
{header(p, slug)}
<main id="main">
{body(p)}
</main>
{footer(p)}
</body>
</html>
'''

def crumbs_schema(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[
        {"@type":"ListItem","position":i+1,"name":n,"item":DOMAIN+"/"+s} for i,(n,s) in enumerate(items)]}

def faq_schema(faqs):
    strip = lambda t: re.sub(r"<[^>]+>", "", t)
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[
        {"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":strip(a)}} for q,a in faqs]}

def faq_html(faqs):
    return '<div class="faq">' + "".join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q,a in faqs) + '</div>'

def band(p):
    return f'''<section class="sec" style="padding-top:0"><div class="wrap"><div class="band">
  <div><h2>Vize sürecinizi birlikte planlayalım</h2><p>Durumunuzu dinleyelim, size uygun vize türünü ve gereken belgeleri netleştirelim. Ön görüşme ücretsizdir.</p></div>
  <div class="cta"><a class="btn btn-gold" href="{p}iletisim/#basvuru">Ön Görüşme Talep Et</a><a class="btn btn-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a></div>
</div></div></section>'''

SIDE_LINKS = COUNTRY_LINKS + TYPE_LINKS

def aside(p, slug, preselect):
    links = "".join(f'<li><a href="{p}{s}">{n}</a></li>' for s,n in SIDE_LINKS if s != slug)
    return f'''<aside class="aside">
  <div class="box"><h3>Ücretsiz ön değerlendirme</h3><p style="font-size:15px;color:var(--muted)">Bilgilerinizi bırakın, uzman danışmanımız sizi arasın.</p>{lead_form(p, preselect, compact=True)}</div>
  <div class="box dark"><h3>Hemen ulaşın</h3><p style="font-size:15px">{HOURS}</p>
    <a class="btn btn-gold" href="tel:{PHONE_TEL}">{ico("phone")} {PHONE_DISPLAY}</a>
    <a class="btn btn-wa" href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp ile Yazın</a></div>
  <div class="box"><h3>Diğer hizmetler</h3><ul>{links}</ul></div>
</aside>'''

def phero(p, h1, lead, trail):
    cr = f'<a href="{p}">Ana Sayfa</a>' + "".join(f'<span>›</span>{n}' for n in trail)
    return f'<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Sayfa yolu">{cr}</nav><h1>{h1}</h1><p>{lead}</p></div></section>'

def write(slug, content):
    out = ROOT / (slug + "index.html" if (slug.endswith("/") or slug == "") else slug)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(content, encoding="utf-8")

def build():
    ctx = dict(ico=ico, FLAGS=FLAGS, lead_form=lead_form, band=band, faq_html=faq_html, WA=WA,
               PHONE_TEL=PHONE_TEL, PHONE_DISPLAY=PHONE_DISPLAY, EMAIL=EMAIL, HOURS=HOURS,
               ADDRESS_LINE=ADDRESS_LINE, ADDRESS_CITY=ADDRESS_CITY, MAP=MAP)
    write("", page("", HOME["title"], HOME["desc"], lambda p: HOME["body"](p, ctx), [faq_schema(FAQ_HOME)]))
    urls = [("", "1.0")]
    for pg in PAGES:
        slug = pg["slug"]
        if pg.get("raw"):
            body = lambda p, pg=pg: pg["body"](p, ctx)
        else:
            def body(p, pg=pg, slug=slug):
                faqs = pg.get("faq", [])
                fq = f'<h2>Sıkça sorulan sorular</h2>{faq_html(faqs)}' if faqs else ""
                return (phero(p, pg["h1"], pg["lead"], [pg.get("crumb", pg["h1"])]) +
                        f'<section class="sec"><div class="wrap layout"><article class="prose">{pg["html"](p, ctx)}{fq}</article>{aside(p, slug, pg.get("pre"))}</div></section>' + band(p))
        schemas = []
        if slug != "404.html":
            schemas.append(crumbs_schema([("Ana Sayfa", "")] + [(pg.get("crumb", pg.get("h1", "")), slug)]))
        if pg.get("faq"): schemas.append(faq_schema(pg["faq"]))
        if pg.get("service"):
            schemas.append({"@context":"https://schema.org","@type":"Service","name":pg["service"],"serviceType":"Vize danışmanlığı",
                            "provider":{"@id":DOMAIN+"/#firma"},"areaServed":"TR","url":DOMAIN+"/"+slug,"description":pg["desc"]})
        robots = "noindex,follow" if slug == "404.html" else "index,follow"
        write(slug, page(slug, pg["title"], pg["desc"], body, schemas, robots=robots))
        if slug != "404.html":
            urls.append((slug, pg.get("prio", "0.8")))
    # ---- blog
    TR_MONTHS = ["Ocak","Şubat","Mart","Nisan","Mayıs","Haziran","Temmuz","Ağustos","Eylül","Ekim","Kasım","Aralık"]
    def trdate(d):
        y, m, dd = d.split("-"); return f"{int(dd)} {TR_MONTHS[int(m)-1]} {y}"
    def blog_index(p):
        cards = "".join(f'''<article class="card"><div class="meta">{trdate(b["date"])} · {b["read"]} okuma</div><h3>{b["h1"]}</h3><p>{b["lead"]}</p><a class="more stretch" href="{p}blog/{b["slug"]}/">Yazıyı oku {ico("arrow")}</a></article>''' for b in POSTS)
        return (phero(p, "Vize Rehberi ve Blog", "Vize başvurularında en çok merak edilen konular: gerekli belgeler, ret nedenleri, mülakat hazırlığı ve daha fazlası.", ["Blog"]) +
                f'<section class="sec"><div class="wrap"><div class="grid g2">{cards}</div></div></section>' + band(p))
    write("blog/", page("blog/", "Vize Rehberi ve Blog | getvisa365",
        "Vize başvurusu rehberleri: Schengen, İngiltere ve Amerika vizesi için gerekli belgeler, ret nedenleri, banka hesabı ve mülakat ipuçları.",
        blog_index, [crumbs_schema([("Ana Sayfa", ""), ("Blog", "blog/")])]))
    urls.append(("blog/", "0.7"))
    for b in POSTS:
        slug = f"blog/{b['slug']}/"
        def body(p, b=b, slug=slug):
            fq = f'<h2>Sıkça sorulan sorular</h2>{faq_html(b["faq"])}' if b.get("faq") else ""
            others = "".join(f'<li><a href="{p}blog/{o["slug"]}/">{o["h1"]}</a></li>' for o in POSTS if o is not b)
            hero = phero(p, b["h1"], b["lead"], [f'<a href="{p}blog/">Blog</a>', b["h1"]])
            hero = hero.replace("</p></div></section>", f'</p><p class="post-meta">Son güncelleme: {trdate(b["date"])} · {b["read"]} okuma</p></div></section>', 1)
            return (hero + f'<section class="sec"><div class="wrap layout"><article class="prose">{b["body"](p, ctx)}{fq}<h2>Diğer rehberler</h2><ul>{others}</ul></article>{aside(p, slug, None)}</div></section>' + band(p))
        art = {"@context":"https://schema.org","@type":"Article","headline":b["h1"],"description":b["desc"],
               "datePublished":b["date"],"dateModified":b["date"],"inLanguage":"tr-TR",
               "author":{"@type":"Organization","name":"getvisa365","url":DOMAIN+"/"},
               "publisher":{"@id":DOMAIN+"/#firma"},"image":DOMAIN+"/assets/img/og-image.png",
               "mainEntityOfPage":DOMAIN+"/"+slug}
        sch = [art, crumbs_schema([("Ana Sayfa",""),("Blog","blog/"),(b["h1"], slug)])]
        if b.get("faq"): sch.append(faq_schema(b["faq"]))
        write(slug, page(slug, b["title"], b["desc"], body, sch))
        urls.append((slug, "0.7"))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(
        f'  <url><loc>{DOMAIN}/{s}</loc><lastmod>2026-12-16</lastmod><priority>{pr}</priority></url>\n' for s, pr in urls) + '</urlset>\n'
    (ROOT / "sitemap.xml").write_text(sm, encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n", encoding="utf-8")
    print("built", len(urls), "pages")

if __name__ == "__main__":
    build()
