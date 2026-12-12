# -*- coding: utf-8 -*-
"""All page texts for getvisa365.com"""

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

GENERAL_DOCS = [
    "Pasaport (dönüş tarihinden sonra en az 3–6 ay geçerli, boş sayfası olan) ve eski pasaportlar",
    "Biyometrik fotoğraf (ülkenin istediği ölçülerde, yakın tarihli)",
    "Çalışma durumuna göre: SGK hizmet dökümü, işveren yazısı ve maaş bordroları; işverenler için vergi levhası, faaliyet belgesi ve ticaret sicil gazetesi; öğrenciler için öğrenci belgesi; emekliler için emeklilik belgesi",
    "Son aylara ait banka hesap dökümü ve varsa tapu, araç ruhsatı gibi varlık belgeleri",
    "Seyahat planı: uçuş ve konaklama rezervasyonu ya da davet mektubu",
    "Nüfus kayıt örneği (tam vukuatlı) ve gerekiyorsa evlilik cüzdanı / doğum belgesi",
]

# ---------------------------------------------------------------- HOME
FAQ_HOME = [
    ("Vize danışmanlığı tam olarak ne işe yarar?",
     "Başvuru kararını ilgili ülke makamları verir; biz ise dosyanızın eksiksiz, tutarlı ve doğru vize kategorisinde hazırlanmasını sağlarız. Doğru form, doğru belge ve doğru anlatım; gereksiz retlerin ve zaman kaybının önüne geçer."),
    ("Vize alacağımı garanti ediyor musunuz?",
     "Hayır. Hiçbir danışmanlık firması vize garantisi veremez; garanti vaat edenlere karşı dikkatli olmanızı öneririz. Bizim taahhüdümüz, dosyanızı mümkün olan en güçlü ve doğru şekilde hazırlamaktır."),
    ("Ön görüşme ücretli mi?",
     "Hayır, ilk değerlendirme görüşmesi ücretsizdir. Durumunuzu dinler, size uygun vize türünü ve yaklaşık süreci anlatırız. Hizmet bedelimizi bu görüşmede net olarak paylaşırız."),
    ("Konsolosluk ücretleri hizmet bedeline dahil mi?",
     "Konsolosluk vize harcı, başvuru merkezi servis ücreti ve sigorta gibi resmi/üçüncü taraf ödemeler hizmet bedelimize dahil değildir ve doğrudan ilgili kuruma ödenir. Tüm kalemleri başvuru öncesinde size yazılı olarak bildiririz."),
    ("Başvuru ne kadar sürer?",
     "Süre ülkeye, vize türüne ve randevu yoğunluğuna göre değişir. Schengen başvurularında karar genellikle 15 gün içinde çıkar, ancak 45 güne kadar uzayabilir. Amerika'da randevu bekleme süreleri dönemsel olarak uzun olabilir. Bu nedenle seyahatinizden olabildiğince önce başlamanızı öneririz."),
    ("Daha önce vize reddi aldım, tekrar başvurabilir miyim?",
     "Çoğu durumda evet. Önce ret gerekçesini birlikte inceler, eksik ya da zayıf kalan noktaları güçlendirerek yeni başvuru veya itiraz stratejisi belirleriz."),
]

def home_body(p, c):
    ico, F = c["ico"], c["FLAGS"]
    def country(flag, name, slug, items):
        li = "".join(f'<li>{ico("check")}<span>{i}</span></li>' for i in items)
        return f'''<article class="card country">
  <div class="top">{F[flag]}<h3 style="margin:0">{name}</h3></div>
  <div class="body"><ul>{li}</ul><a class="more stretch" href="{p}{slug}">Detaylı bilgi {ico("arrow")}</a></div>
</article>'''
    def tcard(icon, title, text, slug):
        return f'<article class="card"><div class="ic">{ico(icon)}</div><h3>{title}</h3><p>{text}</p><a class="more stretch" href="{p}{slug}">İncele {ico("arrow")}</a></article>'
    checks = "".join(f'<li>{ico("check")}{t}</li>' for t in ["Ücretsiz ön görüşme","Şeffaf hizmet bedeli","Kişiye özel evrak listesi"])
    return f'''
<section class="hero"><div class="wrap">
  <div>
    <span class="eyebrow">{ico("shield")} Profesyonel Vize Danışmanlığı</span>
    <h1>İngiltere, Amerika ve Avrupa vizenizde <em>güvenilir rehberiniz</em></h1>
    <p class="lead">Turistik, iş, aile birleşimi ve öğrenci vizelerinde başvuru dosyanızı uzman gözüyle hazırlıyor; formdan randevuya, mülakat hazırlığından sonuca kadar süreci sizinle birlikte yönetiyoruz.</p>
    <div class="cta">
      <a class="btn btn-gold" href="#basvuru">Ücretsiz Ön Değerlendirme</a>
      {f'<a class="btn btn-ghost" href="tel:{c["PHONE_TEL"]}">{ico("phone")} {c["PHONE_DISPLAY"]}</a>' if c["SHOW_PHONE"] else f'<a class="btn btn-ghost" href="https://wa.me/{c["WA"]}" target="_blank" rel="noopener">{ico("chat")} WhatsApp ile Yazın</a>'}
    </div>
    <ul class="hero-checks">{checks}</ul>
  </div>
  <div class="hero-card" id="basvuru">
    <h2>Vize başvurunuzu planlayalım</h2>
    <p class="s">Formu doldurun, uzman danışmanımız sizi arayarak durumunuza uygun yol haritasını paylaşsın.</p>
    {c["lead_form"](p, compact=True)}
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="kicker">Hizmet verdiğimiz ülkeler</span><h2>İngiltere, Amerika ve Schengen bölgesi</h2>
  <p>Türkiye'den en çok başvuru yapılan destinasyonlarda tüm vize kategorileri için uçtan uca danışmanlık sunuyoruz.</p></div>
  <div class="grid g3">
    {country("uk","İngiltere Vizesi","ingiltere-vizesi/",["Standart ziyaretçi (turistik, iş, aile ziyareti)","2, 5 ve 10 yıllık uzun süreli vize","Eş / aile vizesi ve öğrenci vizesi","Online form ve biyometri randevusu"])}
    {country("us","Amerika (ABD) Vizesi","amerika-vizesi/",["B1/B2 turistik ve ticari vize","DS-160 formu ve harç ödemesi","Mülakat randevusu ve provası","Öğrenci (F-1, J-1) ve göçmen vizeleri"])}
    {country("eu","Schengen / Avrupa Vizesi","schengen-vizesi/",["Almanya, Fransa, İtalya, Hollanda, İspanya ve diğerleri","Turistik, ticari, aile ve arkadaş ziyareti","Aile birleşimi ve ulusal (D tipi) vizeler","Sigorta, rezervasyon ve dosya kontrolü"])}
  </div>
</div></section>

<section class="sec sec-alt"><div class="wrap">
  <div class="sec-head"><span class="kicker">Vize türleri</span><h2>Seyahat amacınız ne olursa olsun</h2>
  <p>Her vize kategorisinin kendine özgü şartları vardır. Doğru kategoriyi seçmek, başarılı bir başvurunun ilk adımıdır.</p></div>
  <div class="grid g3">
    {tcard("plane","Turistik Vize","Tatil, gezi ve aile ya da arkadaş ziyareti için kısa süreli vize başvuruları.","turistik-vize/")}
    {tcard("brief","İş (Ticari) Vizesi","Fuar, toplantı, eğitim ve iş görüşmeleri için davet mektubu ve şirket evraklarıyla güçlü dosya.","is-vizesi/")}
    {tcard("family","Aile Birleşimi Vizesi","Yurt dışında yaşayan eşinizin veya ailenizin yanına yerleşmek için uzun süreli vize süreçleri.","aile-birlesimi-vizesi/")}
    {tcard("cap","Öğrenci Vizesi","Üniversite, yüksek lisans, dil okulu ve değişim programları için öğrenci vizesi danışmanlığı.","ogrenci-vizesi/")}
    {tcard("refresh","Vize Reddi Sonrası","Ret gerekçesinin analizi, dosyanın güçlendirilmesi ve yeniden başvuru ya da itiraz stratejisi.","vize-reddi-sonrasi-basvuru/")}
    {tcard("chat","Ücretsiz Ön Görüşme","Hangi vizeye başvurmanız gerektiğinden emin değil misiniz? Birlikte netleştirelim.","iletisim/")}
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="kicker">Nasıl çalışıyoruz</span><h2>4 adımda vize süreci</h2>
  <p>Belirsizliği ortadan kaldıran, her adımı önceden bildiğiniz şeffaf bir süreç.</p></div>
  <div class="steps">
    <div class="step"><h3>Ön değerlendirme</h3><p>Seyahat amacınızı, çalışma durumunuzu ve vize geçmişinizi dinler; doğru vize türünü belirleriz.</p></div>
    <div class="step"><h3>Kişiye özel evrak listesi</h3><p>Size özel belge listesini hazırlar, her belgenin neden istendiğini açıklarız.</p></div>
    <div class="step"><h3>Dosya ve başvuru</h3><p>Başvuru formlarını doldurur, belgeleri kontrol eder, randevu sürecini takip ederiz.</p></div>
    <div class="step"><h3>Randevu ve sonuç</h3><p>Biyometri ya da mülakat öncesi sizi hazırlar, sonuçlanana kadar yanınızda oluruz.</p></div>
  </div>
</div></section>

<section class="sec sec-alt"><div class="wrap split">
  <div>
    <span class="kicker">Neden bizi tercih etmelisiniz?</span>
    <h2>Güven veren, şeffaf ve kişiye özel danışmanlık</h2>
    <p style="color:var(--muted)">Vize başvurusu; doğru belge, tutarlı bilgi ve doğru zamanlama gerektirir. Dosyanızı şablonla değil, sizin durumunuza göre hazırlıyoruz.</p>
    <ul class="checklist">
      <li>{ico("check")}<span><b>Kişiye özel strateji:</b> Çalışan, işveren, öğrenci ya da emekli; her profil için farklı yaklaşım.</span></li>
      <li>{ico("check")}<span><b>Şeffaf ücretlendirme:</b> Hizmet bedeli ve resmi harçlar başvuru öncesinde yazılı olarak bildirilir.</span></li>
      <li>{ico("check")}<span><b>Gerçekçi bilgilendirme:</b> Garanti vaadi yok; güçlü ve zayıf yönlerinizi açıkça konuşuruz.</span></li>
      <li>{ico("check")}<span><b>Kişisel verileriniz güvende:</b> Belgeleriniz KVKK'ya uygun şekilde ve yalnızca başvurunuz için kullanılır.</span></li>
      <li>{ico("check")}<span><b>Ulaşılabilir ekip:</b> Telefon, WhatsApp ve e-posta ile süreç boyunca iletişimdeyiz.</span></li>
    </ul>
  </div>
  <div class="panel">
    <h3>Tek adres, tüm vize türleri</h3>
    <p>Turistik ziyaretten aile birleşimine kadar İngiltere, Amerika ve Schengen ülkeleri için ihtiyaç duyduğunuz tüm vize hizmetleri tek çatı altında.</p>
    <div class="stat-row">
      <div class="stat"><b>30+</b><span>ülke</span></div>
      <div class="stat"><b>6</b><span>vize kategorisi</span></div>
      <div class="stat"><b>365</b><span>gün WhatsApp hattı</span></div>
    </div>
    <a class="btn btn-gold" style="margin-top:28px" href="https://wa.me/{c["WA"]}" target="_blank" rel="noopener">WhatsApp'tan Yazın</a>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  <div class="sec-head"><span class="kicker">Sıkça sorulan sorular</span><h2>Merak edilenler</h2></div>
  {c["faq_html"](FAQ_HOME)}
  <p style="text-align:center;margin-top:26px"><a class="btn btn-line" href="{p}sikca-sorulan-sorular/">Tüm soruları görün</a></p>
</div></section>
{c["band"](p)}
'''

HOME = {
    "title": "getvisa365 | İngiltere, Amerika ve Schengen Vize Danışmanlığı – İstanbul",
    "desc": "İngiltere, Amerika (ABD) ve Schengen vizelerinde profesyonel danışmanlık: turistik, iş, aile birleşimi ve öğrenci vizesi. Evrak hazırlığı, form, randevu ve mülakat desteği. Ücretsiz ön görüşme.",
    "body": home_body,
}

# ---------------------------------------------------------------- COUNTRY PAGES
def uk_html(p, c):
    return f'''
<h2>İngiltere vizesi hakkında</h2>
<p>Türkiye Cumhuriyeti vatandaşları Birleşik Krallık'a (İngiltere, İskoçya, Galler ve Kuzey İrlanda) turistik, ticari veya aile ziyareti amacıyla seyahat etmek için vize almak zorundadır. Başvurular GOV.UK üzerinden online form ile yapılır; ardından vize başvuru merkezinde biyometrik veri (parmak izi ve fotoğraf) verilir ve belgeler teslim edilir.</p>
<p>getvisa365 olarak İngiltere vize başvurunuzun her aşamasında yanınızdayız: doğru vize kategorisinin seçilmesi, online formun eksiksiz doldurulması, belge listesinin hazırlanması ve randevu sürecinin takibi.</p>

<h2>İngiltere vize türleri</h2>
<table>
<tr><th>Vize türü</th><th>Kimler için?</th></tr>
<tr><td><b>Standart Ziyaretçi Vizesi</b> (Standard Visitor)</td><td>Turistik gezi, aile/arkadaş ziyareti, iş toplantısı, konferans, kısa süreli eğitim. Tek seferde genellikle 6 aya kadar kalış.</td></tr>
<tr><td><b>Uzun Süreli Ziyaretçi Vizesi</b></td><td>Sık seyahat edenler için 2, 5 veya 10 yıl geçerli ziyaretçi vizesi.</td></tr>
<tr><td><b>Aile Vizesi</b> (Family visa)</td><td>İngiliz vatandaşı ya da yerleşik statüdeki eşinin/partnerinin yanına yerleşmek isteyenler.</td></tr>
<tr><td><b>Öğrenci Vizesi</b> (Student visa)</td><td>İngiltere'de lisans, yüksek lisans veya uzun süreli eğitim alacak öğrenciler.</td></tr>
<tr><td><b>Çalışma Vizeleri</b></td><td>İngiliz bir işverenden iş teklifi almış kişiler (ör. Skilled Worker).</td></tr>
</table>

<h2>İngiltere turistik vize için gerekli belgeler</h2>
<p>Belge listesi kişinin çalışma durumuna ve seyahat amacına göre değişir. Genel olarak istenen belgeler:</p>
{ul(GENERAL_DOCS)}
<p>İngiltere başvurularında belgelerin İngilizce tercümesi gerekir. Size özel listeyi ön görüşmede hazırlıyoruz.</p>

<h2>Başvuru süreci nasıl işler?</h2>
<ol>
<li><b>Ön değerlendirme:</b> Seyahat amacınız ve profiliniz değerlendirilir, uygun vize türü belirlenir.</li>
<li><b>Online form ve ödeme:</b> GOV.UK üzerindeki başvuru formu doldurulur, vize ücreti online ödenir.</li>
<li><b>Belgelerin hazırlanması:</b> Belgeler kontrol edilir, tercümeleri tamamlanır ve dosya düzenlenir.</li>
<li><b>Biyometri randevusu:</b> Vize başvuru merkezinde parmak izi ve fotoğraf verilir.</li>
<li><b>Karar:</b> Standart başvurularda karar genellikle birkaç hafta içinde verilir; ek ücretli öncelikli hizmet seçenekleri de bulunabilir.</li>
</ol>
<div class="note"><p><b>Önemli:</b> Vize ücretleri, işlem süreleri ve kurallar İngiltere Hükümeti tarafından güncellenebilir. Başvuru anında geçerli resmi bilgileri sizinle paylaşırız.</p></div>
'''

UK_FAQ = [
    ("İngiltere vizesi kaç günde çıkar?", "Standart ziyaretçi vizesi başvurularında karar genellikle biyometri randevusundan sonraki birkaç hafta içinde verilir. Yoğun dönemlerde süre uzayabilir; ek ücretli öncelikli hizmet seçenekleri de mevcuttur."),
    ("İngiltere vizesi ile kaç ay kalabilirim?", "Standart ziyaretçi vizesi ile tek seferde genellikle en fazla 6 ay kalabilirsiniz. Uzun süreli (2, 5, 10 yıllık) vizelerde de her girişte kalış süresi 6 ayı geçmemelidir."),
    ("İngiltere vizesi için banka hesabında ne kadar para olmalı?", "Resmi olarak sabit bir tutar yoktur. Hesaptaki birikimin seyahat masraflarınızı karşılayacak düzeyde olması ve gelirinizle tutarlı olması beklenir. Ani ve açıklanamayan para girişleri olumsuz değerlendirilebilir."),
    ("İngiltere vizesi Schengen vizesi yerine geçer mi?", "Hayır. Birleşik Krallık Schengen bölgesinde değildir; İngiltere vizesi ile Schengen ülkelerine, Schengen vizesi ile de İngiltere'ye giriş yapılamaz."),
]

def us_html(p, c):
    return f'''
<h2>Amerika vizesi hakkında</h2>
<p>Türkiye Cumhuriyeti vatandaşlarının Amerika Birleşik Devletleri'ne turistik veya ticari amaçla seyahat edebilmesi için ABD vizesi alması gerekir. Başvuru süreci online DS-160 formunun doldurulması, vize harcının ödenmesi ve Ankara'daki ABD Büyükelçiliği ya da İstanbul'daki ABD Başkonsolosluğu'nda mülakata girilmesinden oluşur.</p>
<p>Amerika vize sürecinde en kritik aşama mülakattır. getvisa365 olarak formunuzun doğru doldurulmasından mülakat provasına kadar sizi adım adım hazırlıyoruz.</p>

<h2>Amerika vize türleri</h2>
<table>
<tr><th>Vize türü</th><th>Kimler için?</th></tr>
<tr><td><b>B1/B2 Ziyaretçi Vizesi</b></td><td>Turistik gezi, aile ziyareti, tedavi (B2) ile iş toplantısı, fuar ve konferans (B1).</td></tr>
<tr><td><b>F-1 Öğrenci Vizesi</b></td><td>ABD'de akademik eğitim veya dil okuluna kabul almış öğrenciler (I-20 belgesi gerekir).</td></tr>
<tr><td><b>J-1 Değişim Vizesi</b></td><td>Work and Travel, staj, araştırma ve değişim programı katılımcıları (DS-2019 belgesi gerekir).</td></tr>
<tr><td><b>Göçmen Vizeleri</b></td><td>ABD vatandaşı ya da green card sahibi yakınları tarafından dilekçe ile başvurulan aile bazlı vizeler, nişanlı (K-1) vizesi.</td></tr>
</table>

<h2>Amerika vize başvuru adımları</h2>
<ol>
<li><b>DS-160 formu:</b> Kişisel, eğitim, iş ve seyahat geçmişinize ilişkin detaylı online formun eksiksiz doldurulması.</li>
<li><b>Harç ödemesi:</b> Vize başvuru ücretinin (MRV) ödenmesi.</li>
<li><b>Randevu:</b> Mülakat randevusunun alınması ve uygun tarihlerin takip edilmesi.</li>
<li><b>Mülakat hazırlığı:</b> Sık sorulan sorular, profilinize özel olası sorular ve mülakat provası.</li>
<li><b>Mülakat ve sonuç:</b> Konsolosluk görevlisiyle yüz yüze görüşme; onay halinde pasaportunuz vizeli olarak teslim edilir.</li>
</ol>

<h2>Mülakata götürülmesi önerilen belgeler</h2>
{ul(["Geçerli pasaport ve varsa eski pasaportlar", "DS-160 onay sayfası ve randevu onay belgesi", "Harç ödeme dekontu", "Çalışma durumunu gösteren belgeler (işveren yazısı, SGK dökümü, vergi levhası vb.)", "Banka hesap dökümü ve varlık belgeleri", "Türkiye'ye bağlılığınızı gösteren belgeler (aile, iş, mülk)", "Varsa davet mektubu veya etkinlik / fuar kayıt belgesi"])}
<div class="note"><p><b>Bilgi:</b> ABD vizesinde karar, büyük ölçüde mülakattaki tutarlılığa ve Türkiye'ye güçlü bağlarınızı gösterebilmenize dayanır. DS-160'taki bilgilerle mülakattaki beyanlarınızın birebir örtüşmesi gerekir.</p></div>
'''

US_FAQ = [
    ("Amerika vize randevusu ne kadar sürede alınır?", "Randevu bekleme süreleri dönemsel olarak değişir ve zaman zaman aylar sürebilir. Bu nedenle seyahat planınızdan olabildiğince önce başvuru sürecine başlamanızı öneririz."),
    ("DS-160 formunu kendim doldurabilir miyim?", "Evet, ancak formdaki hatalar ya da mülakatla çelişen bilgiler ret nedeni olabilir. Formu sizinle birlikte, belgelerinizle tutarlı şekilde dolduruyoruz."),
    ("Amerika vizesi reddedilirse ne yapmalıyım?", "Ret genellikle 214(b) maddesi kapsamında verilir ve itiraz yolu yoktur; ancak durumunuzdaki değişiklikleri ortaya koyarak yeniden başvuru yapılabilir. Ret sonrası strateji için bizimle görüşebilirsiniz."),
    ("B1/B2 vizesiyle ABD'de çalışabilir miyim?", "Hayır. B1/B2 vizesi turistik ve ticari ziyaret içindir; ABD'de bir işverenden ücret karşılığı çalışmaya izin vermez."),
]

def schengen_html(p, c):
    return f'''
<h2>Schengen vizesi nedir?</h2>
<p>Schengen vizesi, Schengen bölgesindeki 29 Avrupa ülkesine kısa süreli seyahat imkânı tanıyan ortak vizedir. Almanya, Fransa, İtalya, Hollanda, İspanya, Yunanistan, Avusturya, Belçika, İsviçre ve diğer Schengen ülkeleri bu kapsamdadır. Kısa süreli (C tipi) Schengen vizesiyle herhangi bir 180 günlük dönem içinde en fazla 90 gün kalınabilir.</p>

<h2>Hangi ülkeye başvurmalıyım?</h2>
<p>Başvuru, seyahatinizin <b>ana amacı ve en uzun süre kalacağınız ülkenin</b> konsolosluğuna yapılır. Kalış süreleri eşitse ilk giriş yapacağınız ülkeye başvurulur. Yanlış ülkeye yapılan başvurular reddedilebilir; bu nedenle seyahat planınızı birlikte netleştiriyoruz.</p>

<h2>Schengen vize türleri</h2>
<table>
<tr><th>Vize türü</th><th>Açıklama</th></tr>
<tr><td><b>Turistik vize</b></td><td>Tatil ve gezi amaçlı kısa süreli seyahatler.</td></tr>
<tr><td><b>Ticari vize</b></td><td>Fuar, toplantı, iş görüşmesi ve eğitim amaçlı seyahatler; davet mektubu ve şirket belgeleri gerekir.</td></tr>
<tr><td><b>Aile / arkadaş ziyareti</b></td><td>Avrupa'da yaşayan yakınlarınızı ziyaret için; davet eden kişinin belgeleri istenir.</td></tr>
<tr><td><b>Ulusal (D tipi) vizeler</b></td><td>Aile birleşimi, eğitim, çalışma gibi 90 günü aşan kalışlar için ilgili ülkenin ulusal vizesi.</td></tr>
</table>

<h2>Schengen vizesi için gerekli belgeler</h2>
{ul(GENERAL_DOCS + ["Schengen bölgesinde geçerli, en az 30.000 € teminatlı seyahat sağlık sigortası", "Eksiksiz doldurulmuş ve imzalanmış vize başvuru formu"])}

<h2>Ne zaman başvurmalıyım?</h2>
<p>Schengen vizesi başvurusu seyahatten en erken 6 ay, en geç 15 gün önce yapılabilir. Konsoloslukların karar süresi genellikle 15 takvim günüdür, ancak bu süre 45 güne kadar uzayabilir. Özellikle yaz dönemi ve bayram tatillerinde randevu bulmak zorlaştığından erken başvuru büyük avantaj sağlar.</p>
<div class="note"><p><b>İpucu:</b> Daha önce kullandığınız ve kurallara uygun şekilde döndüğünüz vizeler, yeni başvurularınızda daha uzun süreli ve çok girişli vize almanıza katkı sağlayabilir.</p></div>
'''

SCH_FAQ = [
    ("Schengen vizesi ile hangi ülkelere gidebilirim?", "Schengen vizesi ile Schengen bölgesindeki tüm ülkelere seyahat edebilirsiniz. Ancak vizenin üzerinde bölge kısıtlaması varsa yalnızca belirtilen ülkelere giriş yapılabilir. İngiltere ve İrlanda Schengen bölgesinde değildir."),
    ("Schengen vizesi kaç günde çıkar?", "Karar süresi genellikle 15 takvim günüdür; bazı durumlarda 45 güne kadar uzayabilir. Randevu bekleme süresi buna dahil değildir."),
    ("90/180 kuralı nedir?", "Kısa süreli Schengen vizesiyle, herhangi bir 180 günlük dönem içinde Schengen bölgesinde toplam en fazla 90 gün kalabilirsiniz. Bu süre geriye dönük olarak her gün yeniden hesaplanır."),
    ("Seyahat sağlık sigortası zorunlu mu?", "Evet. Tüm Schengen ülkelerinde geçerli, en az 30.000 € teminatlı seyahat sağlık sigortası başvuru için zorunludur."),
]

# ---------------------------------------------------------------- TYPE PAGES
def tourist_html(p, c):
    return f'''
<h2>Turistik vize nedir?</h2>
<p>Turistik vize; tatil, gezi, kültürel etkinlik veya yakın ziyareti amacıyla bir ülkeye kısa süreli seyahat etmenizi sağlayan vize türüdür. İngiltere'de Standart Ziyaretçi Vizesi, Amerika'da B2 vizesi, Schengen ülkelerinde ise C tipi kısa süreli vize olarak karşımıza çıkar.</p>

<h2>Konsolosluklar neye bakar?</h2>
<p>Turistik vize değerlendirmesinde temel soru şudur: <b>Başvuru sahibi seyahatini finanse edebilir mi ve seyahat sonunda ülkesine geri döner mi?</b> Bu nedenle şu unsurlar öne çıkar:</p>
{ul(["Düzenli bir iş ya da gelir kaynağı", "Seyahat masraflarını karşılayacak, gelirle tutarlı birikim", "Türkiye'ye bağlılık: iş, aile, mülk, eğitim", "Tutarlı ve gerçekçi bir seyahat planı", "Önceki vize ve seyahat geçmişi"])}

<h2>Turistik vize için genel belge listesi</h2>
{ul(GENERAL_DOCS)}
<p>Ülkeye özel ek belgeler için <a href="{p}ingiltere-vizesi/">İngiltere</a>, <a href="{p}amerika-vizesi/">Amerika</a> ve <a href="{p}schengen-vizesi/">Schengen</a> sayfalarımıza göz atabilirsiniz.</p>

<h2>Aile ve arkadaş ziyareti</h2>
<p>Yurt dışında yaşayan yakınınızı ziyaret edecekseniz, davet eden kişiden davet mektubu, oturum/vatandaşlık belgesi ve gerekirse masrafları üstlendiğine dair taahhüt istenebilir. Davetiyenin içeriğini ve gereken belgeleri ülkeye göre birlikte hazırlıyoruz.</p>
'''

TOURIST_FAQ = [
    ("Turistik vize için otel rezervasyonu şart mı?", "Çoğu ülke konaklama bilgisini ister. Ödemesiz/iptal edilebilir rezervasyonlar genellikle kabul edilir; yakınınızın yanında kalacaksanız davet mektubu sunulur."),
    ("Çalışmıyorum, turistik vize alabilir miyim?", "Evet. Ev hanımları, öğrenciler ve emekliler de başvurabilir. Bu durumda masrafları karşılayan kişinin (eş, ebeveyn vb.) belgeleri ve sponsorluk yazısı sunulur."),
    ("Turistik vize ile çalışabilir miyim?", "Hayır. Turistik vizeler çalışma izni vermez; bu vizeyle çalışmak ciddi yaptırımlara ve gelecekteki başvurularda retlere yol açabilir."),
]

def business_html(p, c):
    return f'''
<h2>İş (ticari) vizesi nedir?</h2>
<p>Ticari vize; fuar ziyareti, iş toplantısı, müşteri ve tedarikçi görüşmeleri, konferans ve kısa süreli eğitimler için alınan kısa süreli vizedir. Amerika'da B1, İngiltere'de Standart Ziyaretçi Vizesi (iş amaçlı), Schengen ülkelerinde ise ticari amaçlı C tipi vize olarak düzenlenir.</p>
<div class="note"><p>Ticari vize, ziyaret edilen ülkede bir işveren adına ücret karşılığı <b>çalışma</b> izni vermez. Yurt dışında çalışmak için ilgili ülkenin çalışma vizesi gerekir.</p></div>

<h2>Ticari vize için gerekli belgeler</h2>
{ul(["Yurt dışındaki firmadan alınan, ziyaretin amacını ve tarihlerini belirten davet mektubu", "Türkiye'deki şirketinizden görevlendirme yazısı (masrafları kimin karşılayacağı belirtilerek)", "Şirket belgeleri: vergi levhası, faaliyet belgesi, ticaret sicil gazetesi, imza sirküleri", "Fuar ziyaretlerinde fuar kayıt/katılım belgesi", "Şahsi ve şirket banka hesap dökümleri", "SGK hizmet dökümü ve maaş bordroları"] + GENERAL_DOCS[:2])}

<h2>Sık seyahat edenler için çok girişli vize</h2>
<p>Düzenli olarak yurt dışına iş seyahati yapıyorsanız, önceki vizelerinizi kurallara uygun kullandığınızı gösteren bir geçmişle uzun süreli ve çok girişli vize talep edebilirsiniz. Dosyanızı bu hedefe uygun şekilde hazırlıyoruz.</p>

<h2>Şirketlere kurumsal vize desteği</h2>
<p>Çalışanları sık sık yurt dışına seyahat eden şirketler için vize süreçlerini planlıyor, belge şablonlarını hazırlıyor ve tüm başvuruları tek elden takip ediyoruz.</p>
'''

BUSINESS_FAQ = [
    ("Davet mektubu olmadan ticari vize alınır mı?", "Ticari vizede davet mektubu ya da fuar kaydı gibi ziyaret amacını kanıtlayan belgeler genellikle beklenir. Davetiye yoksa seyahat amacına uygun başka bir vize kategorisi değerlendirilebilir."),
    ("Şirket sahibiyim, hangi belgeleri vermeliyim?", "Vergi levhası, faaliyet belgesi, ticaret sicil gazetesi, imza sirküleri ile şahsi ve şirket hesap dökümleri temel belgelerdir. Ülkeye göre ek belge istenebilir."),
]

def family_html(p, c):
    return f'''
<h2>Aile birleşimi vizesi nedir?</h2>
<p>Aile birleşimi vizesi; yurt dışında yasal olarak yaşayan eşinizin, ebeveyninizin veya diğer aile üyelerinizin yanına yerleşmeniz için verilen uzun süreli vizedir. Kısa süreli turistik vizelerden farklı olarak bu başvurular ulusal vize (ör. Schengen ülkelerinde D tipi) kapsamında değerlendirilir ve ülkeden ülkeye önemli farklılıklar gösterir.</p>

<h2>Hangi ülkeler için destek veriyoruz?</h2>
{ul(["<b>Almanya, Hollanda, Fransa, Avusturya, Belçika ve diğer Avrupa ülkeleri:</b> eş ve çocuk birleşimi, ulusal vize başvuruları", "<b>İngiltere:</b> eş/partner ve aile vizeleri (Family visa)", "<b>Amerika:</b> ABD vatandaşı veya green card sahibi yakınların dilekçesiyle başlayan göçmen vizesi süreçleri, nişanlı (K-1) vizesi"])}

<h2>Genel şartlar</h2>
<p>Şartlar ülkeye göre değişmekle birlikte genellikle şu konular değerlendirilir:</p>
{ul(["Evliliğin veya akrabalığın resmi belgelerle kanıtlanması (evlilik cüzdanı, uluslararası aile kayıt örneği, doğum belgesi)", "Yurt dışındaki aile üyesinin oturum statüsü ve gelir durumu", "Uygun konut / barınma koşulları", "Bazı ülkelerde temel düzeyde dil yeterliliği (ör. Almanya için çoğu durumda A1 Almanca)", "Sağlık sigortası"])}

<h2>Süreci nasıl yönetiyoruz?</h2>
<ol>
<li>Ailenizin durumunu ve ilgili ülkenin güncel kurallarını değerlendiriyoruz.</li>
<li>Türkiye'den ve yurt dışından temin edilmesi gereken belgeleri ayrı ayrı listeliyoruz.</li>
<li>Tercüme, apostil ve onay gerektiren belgeleri planlıyoruz.</li>
<li>Başvuru formlarını ve dosyayı hazırlıyor, randevu sürecini takip ediyoruz.</li>
</ol>
<div class="note"><p>Aile birleşimi başvurularında karar süreleri kısa süreli vizelere göre daha uzundur ve aylar sürebilir. Planlamanızı buna göre yapmanızı öneririz.</p></div>
'''

FAMILY_FAQ = [
    ("Almanya aile birleşimi için Almanca şart mı?", "Eş birleşiminde çoğu durumda A1 seviyesinde Almanca belgesi istenir; ancak bazı istisnalar vardır. Durumunuzun istisna kapsamında olup olmadığını birlikte değerlendirebiliriz."),
    ("Aile birleşimi vizesi ne kadar sürer?", "Ülkeye ve dosyaya göre değişmekle birlikte genellikle birkaç ay sürer. Yabancılar dairesi onayı gereken ülkelerde süre uzayabilir."),
]

def student_html(p, c):
    return f'''
<h2>Öğrenci vizesi danışmanlığı</h2>
<p>Yurt dışında lisans, yüksek lisans, doktora, dil okulu ya da değişim programına katılacak öğrenciler için öğrenci vizesi süreçlerinde danışmanlık veriyoruz. Kabul belgenizi aldıktan sonra vize dosyanızı ülkenin şartlarına uygun şekilde hazırlıyoruz.</p>

<h2>Ülkelere göre öğrenci vizeleri</h2>
<table>
<tr><th>Ülke</th><th>Vize</th><th>Temel belge</th></tr>
<tr><td>İngiltere</td><td>Student visa</td><td>Okuldan alınan CAS numarası, İngilizce yeterlilik ve maddi yeterlilik</td></tr>
<tr><td>Amerika</td><td>F-1 / J-1</td><td>Okuldan I-20 veya program sponsorundan DS-2019, SEVIS ücreti ödemesi</td></tr>
<tr><td>Schengen ülkeleri</td><td>Ulusal (D tipi) öğrenci vizesi</td><td>Kabul belgesi, maddi yeterlilik (ör. Almanya'da bloke hesap), sağlık sigortası</td></tr>
</table>
<p>İngiltere'de 6 aya kadar süren kısa dil kursları için öğrenci vizesi yerine ziyaretçi vizesi yeterli olabilir; Schengen ülkelerinde 90 günden kısa kurslar için de kısa süreli vize değerlendirilebilir.</p>

<h2>Öğrenci vizesinde dikkat edilmesi gerekenler</h2>
{ul(["Okul kabulü ile vize başvurusu arasındaki zamanı iyi planlamak", "Maddi yeterliliği gösteren belgelerin (sponsor yazısı, banka dökümü, burs belgesi) tutarlı olması", "Eğitim planının ve kariyer hedefinin açıkça ortaya konması", "Amerika'da mülakatta okul seçimini ve dönüş planını net anlatabilmek"])}
'''

STUDENT_FAQ = [
    ("Okul kabulü olmadan öğrenci vizesine başvurabilir miyim?", "Hayır. Öğrenci vizesi için önce eğitim kurumundan kabul belgesi (İngiltere'de CAS, ABD'de I-20 veya DS-2019) alınması gerekir."),
    ("Masraflarımı ailem karşılayacak, ne gerekir?", "Sponsor olan aile üyesinin gelir ve banka belgeleri, sponsorluk yazısı ve akrabalığı gösteren nüfus kayıt örneği sunulur."),
]

def refusal_html(p, c):
    return f'''
<h2>Vize reddi aldınız, şimdi ne olacak?</h2>
<p>Vize reddi her zaman tekrar başvuru yapamayacağınız anlamına gelmez. Önemli olan, ret gerekçesini doğru okuyup yeni başvuruda bu gerekçeyi ortadan kaldıracak somut değişiklikleri ortaya koymaktır. Aynı dosyayla tekrar başvurmak çoğu zaman aynı sonucu doğurur.</p>

<h2>Sık karşılaşılan ret nedenleri</h2>
{ul(["Seyahat amacının yeterince açık veya inandırıcı bulunmaması", "Türkiye'ye geri dönüş niyetinin yeterince kanıtlanamaması", "Maddi durumun yetersiz veya belgelerle tutarsız görülmesi", "Eksik, hatalı ya da birbiriyle çelişen belgeler", "Başvuru formundaki yanlış veya eksik beyanlar", "Önceki vize ihlalleri"])}

<h2>Ülkelere göre ret sonrası seçenekler</h2>
<table>
<tr><th>Ülke</th><th>Seçenekler</th></tr>
<tr><td>Schengen ülkeleri</td><td>Ret kararına karşı, ret yazısında belirtilen süre ve usulde itiraz edilebilir ya da eksikler giderilerek yeniden başvuru yapılabilir.</td></tr>
<tr><td>İngiltere</td><td>Ziyaretçi vizesi retlerinde genellikle itiraz hakkı yoktur; ret mektubundaki gerekçeler giderilerek yeni başvuru yapılır.</td></tr>
<tr><td>Amerika</td><td>214(b) retlerinde itiraz yolu yoktur; durumunuzdaki değişiklikler ortaya konarak yeniden başvurulabilir.</td></tr>
</table>

<h2>Nasıl yardımcı oluyoruz?</h2>
<ol>
<li>Ret mektubunu ve önceki dosyanızı detaylıca inceliyoruz.</li>
<li>Zayıf noktaları ve çelişkileri tespit ediyoruz.</li>
<li>Yeni başvuru mu, itiraz mı daha uygun; birlikte karar veriyoruz.</li>
<li>Güçlendirilmiş dosyayı hazırlıyor, gerekirse mülakata hazırlık yapıyoruz.</li>
</ol>
<div class="note"><p>Önceki başvurularda yapılan beyanlar kayıtlarda yer alır. Yeni başvurunun önceki beyanlarla tutarlı olması, başarı için kritik önemdedir.</p></div>
'''

REFUSAL_FAQ = [
    ("Ret aldıktan ne kadar süre sonra tekrar başvurabilirim?", "Çoğu ülkede bekleme zorunluluğu yoktur. Ancak ret gerekçesini ortadan kaldıracak bir değişiklik yapmadan hemen başvurmak genellikle önerilmez."),
    ("Vize reddi diğer ülke başvurularımı etkiler mi?", "Başvuru formlarında önceki retler sorulur ve dürüstçe beyan edilmelidir. Ret tek başına diğer başvuruların reddedileceği anlamına gelmez; ancak güçlü bir dosya hazırlamak daha da önem kazanır."),
]

# ---------------------------------------------------------------- CORPORATE
def about_html(p, c):
    ico = c["ico"]
    return f'''
<h2>getvisa365 kimdir?</h2>
<p>getvisa365, İstanbul Maltepe'de hizmet veren bağımsız bir vize danışmanlık firmasıdır. İngiltere, Amerika ve Schengen ülkeleri başta olmak üzere turistik, ticari, aile birleşimi ve öğrenci vizelerinde bireylere ve şirketlere profesyonel destek sunuyoruz.</p>
<p>Adımızdaki <b>365</b>, yılın her günü ulaşılabilir olma ve müşterilerimizin yanında durma anlayışımızı temsil ediyor. Vize başvurusunun stresli ve belirsiz bir süreç olabileceğini biliyoruz; amacımız bu süreci sizin için anlaşılır, planlı ve güvenilir hale getirmek.</p>

<h2>Değerlerimiz</h2>
<div class="grid g2" style="margin-bottom:1.4em">
  <div class="card"><div class="ic">{ico("eye")}</div><h3>Şeffaflık</h3><p>Hizmet bedelimizi, resmi harçları ve süreci başvuru öncesinde açıkça paylaşırız.</p></div>
  <div class="card"><div class="ic">{ico("shield")}</div><h3>Dürüstlük</h3><p>Vize garantisi vaat etmeyiz; dosyanızın güçlü ve zayıf yönlerini açıkça konuşuruz.</p></div>
  <div class="card"><div class="ic">{ico("user")}</div><h3>Kişiye özel hizmet</h3><p>Her başvuru sahibinin hikâyesi farklıdır; dosyanızı şablonla değil, size göre hazırlarız.</p></div>
  <div class="card"><div class="ic">{ico("lock")}</div><h3>Gizlilik</h3><p>Kişisel verilerinizi KVKK'ya uygun şekilde ve yalnızca başvurunuz için işleriz.</p></div>
</div>

<h2>Bağımsız danışmanlık</h2>
<p>getvisa365 herhangi bir büyükelçilik, konsolosluk veya resmi vize başvuru merkezinin temsilcisi değildir. Vize kararları yalnızca ilgili ülke makamları tarafından verilir. Resmi harçlar ve başvuru merkezi ücretleri doğrudan ilgili kurumlara ödenir.</p>
'''

FAQ_ALL = FAQ_HOME + [
    ("Belgelerimi nasıl teslim edeceğim?", "Belgelerinizi ofisimize getirebilir ya da taranmış kopyalarını e-posta veya WhatsApp üzerinden iletebilirsiniz. Orijinal belgeler başvuru merkezine sizin tarafınızdan teslim edilir."),
    ("Başvuru merkezine kendim mi gitmeliyim?", "Biyometrik veri (parmak izi, fotoğraf) gerektiren başvurularda ve mülakatlarda başvuru sahibinin şahsen bulunması zorunludur. Bu aşamalara sizi önceden hazırlıyoruz."),
    ("İstanbul dışından hizmet alabilir miyim?", "Evet. Ön görüşme ve dosya hazırlığını telefon, WhatsApp ve e-posta üzerinden yürütebiliriz. Randevunuz size en uygun başvuru merkezinde alınır."),
    ("Ailecek başvuru yapabilir miyiz?", "Evet. Aile başvurularını birlikte planlar, mümkünse aynı gün randevu alınması için çalışırız. 18 yaş altı çocuklar için ek belgeler (ör. muvafakatname) gerekebilir."),
    ("getvisa365'in ofisi nerede?", "Ofisimiz İstanbul Anadolu yakasında, Maltepe'deki Ritim İstanbul'dadır: Cevizli Mah. Tansel Cad. No:64-68, 34846 Maltepe / İstanbul. Kartal, Kadıköy, Ataşehir ve Pendik'e yakın olduğumuz için Anadolu yakasından gelen başvuru sahipleri bize kolayca ulaşabilir."),
    ("Çalışma saatleriniz nedir?", "Pazartesi – Cumartesi 09:00 – 18:00 saatleri arasında hizmet veriyoruz. WhatsApp hattımıza her zaman yazabilirsiniz; mesai saatleri dışında gelen mesajlara ilk iş günü dönüş yapıyoruz."),
    ("Hangi ülkelerin vizeleri için danışmanlık veriyorsunuz?", "İngiltere, Amerika Birleşik Devletleri ve Almanya, Fransa, İtalya, Hollanda, İspanya, Yunanistan dahil tüm Schengen ülkeleri için turistik, iş (ticari), aile birleşimi ve öğrenci vizelerinde danışmanlık veriyoruz. Ayrıca vize reddi sonrası yeniden başvuru desteği sunuyoruz."),
    ("Vize danışmanlık ücretiniz ne kadar?", "Hizmet bedeli ülkeye, vize türüne ve başvuru sahibi sayısına göre değişir. Ücretsiz ön görüşmede durumunuzu dinledikten sonra hizmet bedelini ve konsolosluk harcı gibi resmi ödemeleri ayrı ayrı, yazılı olarak bildiriyoruz. Gizli ücret yoktur."),
    ("Schengen vizesine ne kadar önce başvurmalıyım?", "Schengen kurallarına göre başvuru, seyahatten en erken 6 ay, en geç 15 gün önce yapılabilir. Yaz ve bayram dönemlerinde randevu bulmak zorlaştığı için seyahatinizden 2–3 ay önce hazırlığa başlamanızı öneriyoruz."),
    ("Birden fazla Schengen ülkesine gideceğim, hangisine başvurmalıyım?", "En uzun süre kalacağınız ülkenin konsolosluğuna başvurmanız gerekir. Kalış süreleri eşitse ilk giriş yapacağınız ülkeye başvurursunuz. Yanlış ülkeye başvuru reddedilme nedeni olabileceği için güzergahınızı ön görüşmede birlikte netleştiriyoruz."),
    ("Amerika vize mülakatına hazırlanmama yardım ediyor musunuz?", "Evet. DS-160 formunun doğru doldurulmasının yanında, mülakatta sık sorulan sorular üzerinden prova yapıyor ve dosyanızla tutarlı, kısa ve net cevaplar vermeniz için sizi hazırlıyoruz. Mülakata başvuru sahibi şahsen katılır."),
    ("Vize başvurusunda banka hesabımda ne kadar para olmalı?", "Çoğu ülke tek bir sabit tutar şart koşmaz; konsolosluk, birikimin seyahat masraflarını karşılayıp karşılamadığına ve paranın kaynağının açık olup olmadığına bakar. Başvurudan hemen önce hesaba toplu para yatırmak şüphe uyandırabilir. Düzenli maaş ya da gelir hareketleri genellikle daha güçlü bir göstergedir."),
    ("Vize danışmanlığı yerine başvuruyu kendim yapabilir miyim?", "Evet, vize başvurusu herkesin kendi başına yapabileceği bir işlemdir. Danışmanlık; doğru vize türünü seçmek, belgeleri eksiksiz ve tutarlı hazırlamak ve zaman kaybını önlemek isteyenler için bir destek hizmetidir. Özellikle daha önce ret almış ya da durumu karmaşık olan başvuru sahiplerine fayda sağlar."),
] + UK_FAQ[:2] + US_FAQ[:2] + SCH_FAQ[:3]

def contact_body(p, c):
    ico = c["ico"]
    return f'''
<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Sayfa yolu"><a href="{p}">Ana Sayfa</a><span>›</span>İletişim</nav>
<h1>İletişim</h1><p>Vize başvurunuz hakkında bilgi almak ve ücretsiz ön değerlendirme için bize ulaşın.</p></div></section>
<section class="sec"><div class="wrap split" style="align-items:start">
  <div>
    <h2>Bize ulaşın</h2>
    <div class="contact-cards">
      {f'<div class="ccard"><div class="ic">{ico("phone")}</div><div><h3>Telefon</h3><p><a href="tel:{c["PHONE_TEL"]}">{c["PHONE_DISPLAY"]}</a></p></div></div>' if c["SHOW_PHONE"] else ""}
      <div class="ccard"><div class="ic" style="background:#E7F6EE;color:#1FAF5A">{ico("chat")}</div><div><h3>WhatsApp</h3><p><a href="https://wa.me/{c["WA"]}" target="_blank" rel="noopener">WhatsApp üzerinden yazın</a></p></div></div>
      {f'<div class="ccard"><div class="ic">{ico("mail")}</div><div><h3>E-posta</h3><p><a href="mailto:{c["EMAIL"]}">{c["EMAIL"]}</a></p></div></div>' if c["EMAIL"] else ""}
      <div class="ccard"><div class="ic">{ico("pin")}</div><div><h3>Adres</h3><p>{c["ADDRESS_LINE"]}<br>{c["ADDRESS_CITY"]}</p></div></div>
      <div class="ccard"><div class="ic">{ico("clock")}</div><div><h3>Çalışma saatleri</h3><p>{c["HOURS"]}</p></div></div>
    </div>
    <div data-map="{c["MAP"]}" style="margin-top:20px;background:var(--bg);border:1px dashed #C9D3E0;border-radius:14px;padding:30px;text-align:center">
      <p style="color:var(--muted);font-size:15px">Haritayı görüntülemek için tıklayın. Harita Google Haritalar tarafından sağlanır.</p>
      <button class="btn btn-line" type="button">{ico("pin")} Haritayı Göster</button>
    </div>
  </div>
  <div class="card" id="basvuru" style="padding:34px">
    <h2 style="font-size:1.6rem">Ön değerlendirme formu</h2>
    <p style="color:var(--muted)">Formu doldurun; uzman danışmanımız mesai saatleri içinde sizi arasın.</p>
    {c["lead_form"](p)}
  </div>
</div></section>
'''

def kvkk_html(p, c):
    return f'''
<p><b>Son güncelleme:</b> 10.12.2026</p>
<p>Bu aydınlatma metni, 6698 sayılı Kişisel Verilerin Korunması Kanunu ("KVKK") kapsamında, veri sorumlusu sıfatıyla getvisa365 ("Firma") tarafından kişisel verilerinizin hangi amaçlarla ve nasıl işlendiği konusunda sizi bilgilendirmek amacıyla hazırlanmıştır.</p>

<h2>1. Veri sorumlusu</h2>
<p>getvisa365 – {c["ADDRESS_LINE"]}, {c["ADDRESS_CITY"]}<br>{("E-posta: " + c["EMAIL"] + " · ") if c["EMAIL"] else ""}{("Telefon: " + c["PHONE_DISPLAY"]) if c["SHOW_PHONE"] else "WhatsApp üzerinden de ulaşabilirsiniz."}</p>

<h2>2. İşlenen kişisel veriler</h2>
{ul(["<b>Kimlik ve iletişim bilgileri:</b> ad soyad, telefon, e-posta, adres", "<b>Seyahat ve başvuru bilgileri:</b> pasaport bilgileri, seyahat tarihleri ve amacı, önceki vize geçmişi", "<b>Mesleki ve mali bilgiler:</b> çalışma durumu, işveren/şirket belgeleri, gelir ve banka bilgileri", "<b>Aile bilgileri:</b> nüfus kayıt bilgileri, evlilik ve akrabalık belgeleri", "<b>Görsel veriler:</b> vize başvurusu için gerekli biyometrik fotoğraflar", "Web sitemizdeki formlar aracılığıyla ilettiğiniz diğer bilgiler"])}

<h2>3. İşleme amaçları</h2>
{ul(["Ön değerlendirme talebinizin alınması ve sizinle iletişime geçilmesi", "Vize danışmanlık hizmetinin sunulması, başvuru dosyasının hazırlanması ve takibi", "Hizmet sözleşmesinin kurulması ve ifası, faturalandırma", "Yasal yükümlülüklerin yerine getirilmesi ve olası uyuşmazlıklarda hakların korunması"])}

<h2>4. Hukuki sebepler</h2>
<p>Kişisel verileriniz KVKK'nın 5. maddesinde yer alan; bir sözleşmenin kurulması veya ifasıyla doğrudan ilgili olması, hukuki yükümlülüğün yerine getirilmesi, bir hakkın tesisi, kullanılması veya korunması ve temel hak ve özgürlüklerinize zarar vermemek kaydıyla meşru menfaatimiz hukuki sebeplerine; gerekli hallerde ise açık rızanıza dayanılarak işlenir.</p>

<h2>5. Aktarım</h2>
<p>Kişisel verileriniz, vize başvurunuzun yapılabilmesi amacıyla ve sizin talebiniz doğrultusunda ilgili ülkenin büyükelçilik/konsolosluklarına ve yetkilendirilmiş vize başvuru merkezlerine; hizmetin yürütülmesi için çalıştığımız tercüme bürosu, sigorta şirketi gibi iş ortaklarına; e-posta, form ve barındırma altyapısı sağlayan hizmet sağlayıcılara (sunucuları yurt dışında bulunabilir) ve yasal zorunluluk halinde yetkili kamu kurumlarına, KVKK'nın 8. ve 9. maddelerine uygun olarak aktarılabilir.</p>

<h2>6. Toplama yöntemi</h2>
<p>Kişisel verileriniz web sitemizdeki formlar, telefon, WhatsApp, e-posta ve yüz yüze görüşmeler aracılığıyla, sözlü, yazılı veya elektronik ortamda toplanmaktadır.</p>

<h2>7. Saklama süresi</h2>
<p>Kişisel verileriniz, işleme amacının gerektirdiği süre ve ilgili mevzuatta öngörülen zamanaşımı süreleri boyunca saklanır; sürenin sona ermesiyle silinir, yok edilir veya anonim hale getirilir.</p>

<h2>8. Haklarınız</h2>
<p>KVKK'nın 11. maddesi uyarınca; kişisel verilerinizin işlenip işlenmediğini öğrenme, işlenmişse buna ilişkin bilgi talep etme, işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme, yurt içinde veya yurt dışında aktarıldığı üçüncü kişileri bilme, eksik veya yanlış işlenmişse düzeltilmesini, KVKK'da öngörülen şartlar çerçevesinde silinmesini veya yok edilmesini isteme, bu işlemlerin aktarıldığı üçüncü kişilere bildirilmesini isteme, münhasıran otomatik sistemlerle analiz edilmesi suretiyle aleyhinize bir sonuç ortaya çıkmasına itiraz etme ve kanuna aykırı işleme sebebiyle zarara uğramanız halinde zararın giderilmesini talep etme haklarına sahipsiniz.</p>
<p>Taleplerinizi yukarıdaki adrese yazılı olarak{(" veya " + c["EMAIL"] + " adresine e-posta ile") if c["EMAIL"] else " ya da sitemizdeki iletişim formu aracılığıyla"} iletebilirsiniz. Başvurunuz en geç 30 gün içinde ücretsiz olarak sonuçlandırılır.</p>
'''

def cookie_html(p, c):
    return f'''
<p><b>Son güncelleme:</b> 10.12.2026</p>
<h2>Çerez nedir?</h2>
<p>Çerezler, ziyaret ettiğiniz web sitelerinin tarayıcınıza kaydettiği küçük metin dosyalarıdır.</p>
<h2>Sitemizde kullanılan çerezler</h2>
<p>getvisa365.com, reklam veya kullanıcı takibi amaçlı çerez kullanmaz ve ziyaretçi davranışlarını izleyen bir analiz aracı içermez. Sitenin temel işlevleri için çerez gerekmemektedir.</p>
<h2>Üçüncü taraf içerikler</h2>
<p>İletişim sayfamızdaki harita, yalnızca siz "Haritayı Göster" düğmesine tıkladığınızda Google Haritalar'dan yüklenir. Bu durumda Google, kendi politikaları doğrultusunda çerez kullanabilir. WhatsApp bağlantılarına tıkladığınızda WhatsApp'ın kendi gizlilik politikası geçerlidir.</p>
<h2>Çerezleri yönetme</h2>
<p>Tarayıcınızın ayarlarından çerezleri dilediğiniz zaman silebilir veya engelleyebilirsiniz.</p>
<p>Kişisel verilerinizin işlenmesine ilişkin detaylı bilgi için <a href="{p}kvkk-aydinlatma-metni/">KVKK Aydınlatma Metni</a>'ni inceleyebilirsiniz.</p>
'''

def notfound_body(p, c):
    return f'''<section class="sec" style="text-align:center;padding:120px 0"><div class="wrap">
<span class="kicker">404</span><h1>Aradığınız sayfa bulunamadı</h1>
<p style="color:var(--muted)">Sayfa taşınmış ya da kaldırılmış olabilir.</p>
<p><a class="btn btn-navy" href="/">Ana sayfaya dön</a></p></div></section>'''

PAGES = [
    dict(slug="ingiltere-vizesi/", crumb="İngiltere Vizesi", service="İngiltere vize danışmanlığı", pre="İngiltere – Turistik / Ziyaret", prio="0.9",
         title="İngiltere Vizesi 2026: Gerekli Belgeler, Başvuru ve Danışmanlık | getvisa365",
         desc="İngiltere vizesi başvurusu için gerekli belgeler, vize türleri ve başvuru adımları. Standart ziyaretçi, aile ve öğrenci vizesinde profesyonel danışmanlık. Ücretsiz ön görüşme.",
         h1="İngiltere Vizesi Danışmanlığı",
         lead="Standart ziyaretçi, uzun süreli, aile ve öğrenci vizelerinde online formdan biyometri randevusuna kadar uçtan uca destek.",
         html=uk_html, faq=UK_FAQ),
    dict(slug="amerika-vizesi/", crumb="Amerika Vizesi", service="Amerika (ABD) vize danışmanlığı", pre="Amerika – B1/B2 Turistik / İş", prio="0.9",
         title="Amerika Vizesi 2026: DS-160, Mülakat ve Gerekli Belgeler | getvisa365",
         desc="ABD vizesi başvurusu: B1/B2, öğrenci ve göçmen vizeleri, DS-160 formu, randevu ve mülakat hazırlığı. Amerika vize danışmanlığında profesyonel destek.",
         h1="Amerika (ABD) Vizesi Danışmanlığı",
         lead="B1/B2 turistik ve ticari vize, öğrenci ve göçmen vizelerinde DS-160 formundan mülakat provasına kadar yanınızdayız.",
         html=us_html, faq=US_FAQ),
    dict(slug="schengen-vizesi/", crumb="Schengen Vizesi", service="Schengen vize danışmanlığı", pre="Schengen – Turistik", prio="0.9",
         title="Schengen Vizesi 2026: Gerekli Belgeler ve Başvuru Rehberi | getvisa365",
         desc="Almanya, Fransa, İtalya, Hollanda, İspanya ve tüm Schengen ülkeleri için vize başvurusu. Gerekli belgeler, başvuru süreleri, 90/180 kuralı ve profesyonel danışmanlık.",
         h1="Schengen (Avrupa) Vizesi Danışmanlığı",
         lead="29 Schengen ülkesine turistik, ticari ve aile ziyareti vizelerinde doğru ülke seçiminden dosya hazırlığına kadar profesyonel destek.",
         html=schengen_html, faq=SCH_FAQ),
    dict(slug="turistik-vize/", crumb="Turistik Vize", service="Turistik vize danışmanlığı", pre="Schengen – Turistik",
         title="Turistik Vize Başvurusu: Şartlar ve Gerekli Belgeler | getvisa365",
         desc="İngiltere, Amerika ve Schengen turistik vize başvurusu için şartlar, gerekli belgeler ve konsoloslukların değerlendirme kriterleri. Turistik vize danışmanlığı.",
         h1="Turistik Vize Danışmanlığı",
         lead="Tatil, gezi ve aile ya da arkadaş ziyareti için kısa süreli vize başvurularınızı güçlü ve eksiksiz bir dosyayla hazırlıyoruz.",
         html=tourist_html, faq=TOURIST_FAQ),
    dict(slug="is-vizesi/", crumb="İş (Ticari) Vizesi", service="Ticari vize danışmanlığı", pre="Schengen – İş / Ticari",
         title="İş (Ticari) Vizesi: Fuar ve Toplantı Vizesi Başvurusu | getvisa365",
         desc="Fuar, iş toplantısı ve konferans için ticari vize başvurusu. Davet mektubu, şirket belgeleri ve çok girişli vize için profesyonel danışmanlık. Kurumsal vize desteği.",
         h1="İş (Ticari) Vizesi Danışmanlığı",
         lead="Fuar, toplantı, konferans ve iş görüşmeleriniz için davet mektubundan şirket belgelerine kadar eksiksiz ticari vize dosyası.",
         html=business_html, faq=BUSINESS_FAQ),
    dict(slug="aile-birlesimi-vizesi/", crumb="Aile Birleşimi Vizesi", service="Aile birleşimi vize danışmanlığı", pre="Avrupa – Aile Birleşimi",
         title="Aile Birleşimi Vizesi: Almanya, Avrupa, İngiltere ve ABD | getvisa365",
         desc="Almanya ve diğer Avrupa ülkeleri, İngiltere ve Amerika için aile birleşimi ve eş vizesi başvurusu. Şartlar, belgeler ve süreç yönetimi için profesyonel danışmanlık.",
         h1="Aile Birleşimi Vizesi Danışmanlığı",
         lead="Yurt dışındaki eşinizin ve ailenizin yanına yerleşmeniz için uzun süreli vize süreçlerinde belge planlamasından başvuruya kadar destek.",
         html=family_html, faq=FAMILY_FAQ),
    dict(slug="ogrenci-vizesi/", crumb="Öğrenci Vizesi", service="Öğrenci vizesi danışmanlığı", pre="Avrupa – Öğrenci / Ulusal Vize",
         title="Öğrenci Vizesi: İngiltere, Amerika (F-1) ve Avrupa | getvisa365",
         desc="Yurt dışında eğitim için öğrenci vizesi başvurusu: İngiltere Student visa, ABD F-1/J-1 ve Avrupa ulusal öğrenci vizeleri. Gerekli belgeler ve profesyonel danışmanlık.",
         h1="Öğrenci Vizesi Danışmanlığı",
         lead="Üniversite, yüksek lisans, dil okulu ve değişim programları için öğrenci vizesi dosyanızı ülke şartlarına uygun hazırlıyoruz.",
         html=student_html, faq=STUDENT_FAQ),
    dict(slug="vize-reddi-sonrasi-basvuru/", crumb="Vize Reddi Sonrası", service="Vize reddi sonrası danışmanlık", pre="Vize reddi sonrası yeniden başvuru",
         title="Vize Reddi Sonrası Ne Yapılmalı? İtiraz ve Yeniden Başvuru | getvisa365",
         desc="Schengen, İngiltere veya Amerika vize reddi aldıysanız ret nedenleri, itiraz hakkı ve yeniden başvuru stratejisi. Ret sonrası profesyonel vize danışmanlığı.",
         h1="Vize Reddi Sonrası Başvuru",
         lead="Ret gerekçesini analiz ediyor, dosyanızı güçlendiriyor ve yeniden başvuru ya da itiraz için doğru stratejiyi birlikte belirliyoruz.",
         html=refusal_html, faq=REFUSAL_FAQ),
    dict(slug="hakkimizda/", crumb="Hakkımızda", prio="0.6",
         title="Hakkımızda | getvisa365 Vize Danışmanlık – Maltepe, İstanbul",
         desc="getvisa365, İstanbul Maltepe'de İngiltere, Amerika ve Schengen vizelerinde şeffaf ve kişiye özel hizmet sunan bağımsız vize danışmanlık firmasıdır.",
         h1="Hakkımızda",
         lead="Vize sürecini anlaşılır, planlı ve güvenilir hale getirmek için çalışıyoruz.",
         html=about_html),
    dict(slug="sikca-sorulan-sorular/", crumb="Sıkça Sorulan Sorular", prio="0.7",
         title="Vize Hakkında Sıkça Sorulan Sorular | getvisa365",
         desc="Vize başvurusu, süreler, ücretler, ret sonrası başvuru, İngiltere, Amerika ve Schengen vizeleri hakkında sıkça sorulan sorular ve cevapları.",
         h1="Sıkça Sorulan Sorular",
         lead="Vize başvuruları hakkında en çok merak edilen soruların cevapları.",
         html=lambda p, c: "", faq=FAQ_ALL),
    dict(slug="iletisim/", crumb="İletişim", raw=True, prio="0.7",
         title="İletişim | getvisa365 Vize Danışmanlık – Maltepe, İstanbul",
         desc="getvisa365 vize danışmanlık iletişim bilgileri: telefon, WhatsApp, e-posta ve Maltepe Ritim İstanbul ofis adresi. Ücretsiz ön değerlendirme formu.",
         body=contact_body),
    dict(slug="kvkk-aydinlatma-metni/", crumb="KVKK Aydınlatma Metni", prio="0.3",
         title="KVKK Aydınlatma Metni | getvisa365",
         desc="getvisa365 kişisel verilerin korunması ve işlenmesine ilişkin KVKK aydınlatma metni.",
         h1="KVKK Aydınlatma Metni",
         lead="Kişisel verilerinizin işlenmesine ilişkin bilgilendirme.",
         html=kvkk_html),
    dict(slug="cerez-politikasi/", crumb="Çerez Politikası", prio="0.3",
         title="Çerez Politikası | getvisa365",
         desc="getvisa365.com çerez politikası: sitemizde kullanılan çerezler ve üçüncü taraf içerikler hakkında bilgi.",
         h1="Çerez Politikası",
         lead="Sitemizde çerezlerin nasıl kullanıldığına dair bilgilendirme.",
         html=cookie_html),
    dict(slug="404.html", raw=True,
         title="Sayfa bulunamadı | getvisa365", desc="Aradığınız sayfa bulunamadı.", body=notfound_body),
]
