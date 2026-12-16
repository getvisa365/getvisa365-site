# -*- coding: utf-8 -*-
"""Blog posts for getvisa365.com"""

def ul(items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def ol(items):
    return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

NOTE = '<div class="note"><p>Bu yazı genel bilgilendirme amaçlıdır. Vize kuralları, ücretleri ve istenen belgeler ülkeye ve döneme göre değişebilir; başvurudan önce ilgili konsolosluğun güncel duyurularını kontrol edin veya bizden ücretsiz ön değerlendirme alın.</p></div>'

# ------------------------------------------------------------------ 1
def p_schengen_docs(p, c):
    return f'''
<p>Schengen vizesi başvurularında retlerin önemli bir kısmı eksik ya da birbiriyle çelişen belgelerden kaynaklanır. Bu rehberde Türkiye'den yapılan kısa süreli (C tipi) turistik ve ticari Schengen başvurularında genellikle istenen belgeleri, çalışma durumuna göre eklenmesi gerekenleri ve sık yapılan hataları bir arada bulabilirsiniz.</p>

<h2>Herkesten istenen temel belgeler</h2>
{ul([
 "<b>Pasaport:</b> Son 10 yıl içinde düzenlenmiş, Schengen bölgesinden çıkış tarihinden sonra en az 3 ay geçerli ve en az 2 boş sayfası olan pasaport. Varsa eski pasaportlarınızı da ekleyin; önceki vizeleriniz başvurunuzu güçlendirir.",
 "<b>Başvuru formu:</b> Eksiksiz doldurulmuş ve imzalanmış vize başvuru formu.",
 "<b>Biyometrik fotoğraf:</b> Son 6 ay içinde çekilmiş, beyaz fonlu, ilgili ülkenin istediği ölçülerde fotoğraf.",
 "<b>Seyahat sağlık sigortası:</b> Tüm Schengen ülkelerinde geçerli, en az 30.000 € teminatlı ve seyahat tarihlerinizin tamamını kapsayan poliçe.",
 "<b>Uçuş rezervasyonu:</b> Gidiş-dönüş rezervasyon. Vize çıkmadan bilet satın almanız genellikle beklenmez.",
 "<b>Konaklama:</b> Otel rezervasyonu ya da yakınınızın yanında kalacaksanız davet mektubu.",
 "<b>Nüfus kayıt örneği:</b> Tam vukuatlı nüfus kayıt örneği (e-Devlet'ten alınabilir).",
 "<b>Banka hesap dökümü:</b> Genellikle son 3 aya ait, kaşeli/imzalı veya e-imzalı hesap dökümü.",
])}

<h2>Çalışma durumuna göre ek belgeler</h2>
<table>
<tr><th>Durum</th><th>Genellikle istenenler</th></tr>
<tr><td>Çalışan</td><td>İşveren yazısı (izin tarihleri ve görev bilgisiyle), son 3 aylık maaş bordrosu, SGK hizmet dökümü, işyerinin vergi levhası veya faaliyet belgesi</td></tr>
<tr><td>İşveren / şirket sahibi</td><td>Vergi levhası, faaliyet belgesi, ticaret sicil gazetesi, imza sirküleri, şirket ve şahsi hesap dökümleri</td></tr>
<tr><td>Serbest meslek</td><td>Vergi levhası, oda kaydı / faaliyet belgesi, son dönem beyannameleri</td></tr>
<tr><td>Öğrenci</td><td>Öğrenci belgesi; masrafları aile karşılıyorsa sponsor dilekçesi ve sponsorun gelir belgeleri</td></tr>
<tr><td>Emekli</td><td>Emekli maaş belgesi / hesap dökümü</td></tr>
<tr><td>Çalışmayan</td><td>Masrafları karşılayan eşin veya ailenin gelir belgeleri ve sponsorluk dilekçesi</td></tr>
</table>

<h2>18 yaş altı başvurular</h2>
<p>Çocuklar için doğum belgesi veya nüfus kayıt örneği istenir. Çocuk ebeveynlerden yalnızca biriyle ya da başka biriyle seyahat edecekse, seyahat etmeyen ebeveyn(ler)den noter onaylı muvafakatname genellikle zorunludur.</p>

<h2>Hangi ülkeye başvurmalısınız?</h2>
<p>Başvuru, seyahatinizin ana amacının gerçekleştiği ve en uzun süre kalacağınız ülkeye yapılır. Kalış süreleri eşitse ilk giriş yapacağınız ülkeye başvurulur. Yanlış ülkeye yapılan başvuru reddedilebilir veya ileride vize kullanımınız sorgulanabilir. Detaylar için <a href="{p}schengen-vizesi/">Schengen vizesi</a> sayfamıza bakabilirsiniz.</p>

<h2>Sık yapılan hatalar</h2>
{ol([
 "Banka hesabına başvurudan hemen önce açıklanamayan büyük tutarlar yatırmak.",
 "Formdaki tarihlerle rezervasyon ve sigorta tarihlerinin uyuşmaması.",
 "İşveren yazısında izin tarihlerinin veya dönüş tarihinin belirtilmemesi.",
 "Seyahat planı ile başvurulan ülkenin uyuşmaması.",
 "Önceki retleri formda beyan etmemek.",
])}

<h2>Yeni: Sınırda dijital giriş-çıkış kaydı (EES)</h2>
<p>Avrupa Birliği'nin Giriş-Çıkış Sistemi (EES), Nisan 2026'dan itibaren Schengen sınırlarında tam olarak uygulanıyor. Pasaporta damga basılmıyor; giriş ve çıkışlarınız yüz görüntüsü ve biyometrik verilerle dijital olarak kaydediliyor. Bu, vize başvurusu için istenen belgeleri değiştirmiyor; ancak 90/180 gün kuralının aşılması artık otomatik olarak tespit ediliyor. Sınır geçişleri için havalimanında her zamankinden fazla zaman ayırmanızı öneririz.</p>
{NOTE}
'''

# ------------------------------------------------------------------ 2
def p_refusal(p, c):
    return f'''
<p>Vize reddi can sıkıcıdır, ama çoğu zaman önlenebilir. Konsolosluklar ret kararında genellikle belirli gerekçe kodlarına veya kısa açıklamalara yer verir. Bu gerekçelerin büyük kısmı, başvurudan önce dosyanın doğru hazırlanmasıyla ortadan kaldırılabilecek sorunlardır.</p>

<h2>1. Seyahat amacının yeterince açık olmaması</h2>
<p>Konsolosluk, ne için ve nereye gittiğinizi net olarak anlayamazsa başvuruyu reddedebilir. Belirsiz bir seyahat planı, birden fazla ülke arasında dağınık rezervasyonlar ya da amaca uymayan belgeler bu soruna yol açar.</p>
<p><b>Nasıl önlenir?</b> Gün gün kısa bir seyahat planı hazırlayın; uçuş, konaklama ve varsa davet mektubunun aynı hikâyeyi anlattığından emin olun. Ticari seyahatlerde davet eden firmanın yazısı, ziyaretin amacını ve tarihlerini açıkça belirtmelidir.</p>

<h2>2. Geri dönüş niyetinin kanıtlanamaması</h2>
<p>En sık görülen ret nedenlerinden biridir. Konsolosluk, seyahat sonunda Türkiye'ye döneceğinize ikna olmak ister.</p>
<p><b>Nasıl önlenir?</b> Türkiye'ye bağlılığınızı gösteren belgeleri eksiksiz sunun: düzenli iş ve SGK kaydı, işveren yazısında izin ve dönüş tarihi, şirket sahipliği, tapu, aile bağları, devam eden eğitim. Daha önce aldığınız ve kurallara uygun kullandığınız vizeler de güçlü bir göstergedir.</p>

<h2>3. Maddi durumun yetersiz ya da tutarsız görünmesi</h2>
<p>Sorun çoğu zaman bakiyenin düşük olması değil, gelirle uyumsuz olmasıdır. Başvurudan birkaç gün önce hesaba yatırılan ve kaynağı açıklanamayan büyük tutarlar şüphe uyandırır.</p>
<p><b>Nasıl önlenir?</b> Birkaç aylık düzenli hesap hareketi gösterin. Büyük bir giriş varsa kaynağını belgeleyin (araç satışı, ikramiye vb.). Bu konuyu ayrıntılı ele aldığımız <a href="{p}blog/vize-icin-banka-hesabinda-ne-kadar-para-olmali/">banka hesabı rehberimize</a> göz atabilirsiniz.</p>

<h2>4. Eksik, hatalı veya çelişkili belgeler</h2>
<p>Formdaki bilgilerle belgelerin uyuşmaması, tarih hataları, imzasız belgeler veya eksik tercümeler doğrudan ret sebebi olabilir.</p>
<p><b>Nasıl önlenir?</b> Başvurudan önce her belgeyi formla karşılaştırın: isimler, tarihler, adresler ve unvanlar birebir aynı olmalı.</p>

<h2>5. Yanlış veya eksik beyan</h2>
<p>Önceki bir vize reddini ya da seyahat geçmişini gizlemek, ret nedeninin ötesine geçerek ileride ciddi sorunlara yol açabilir. Başvuru kayıtları ülkeler arasında paylaşılabilir.</p>
<p><b>Nasıl önlenir?</b> Formdaki her soruyu dürüst ve eksiksiz yanıtlayın. Önceki bir ret varsa, gerekçesini ve o tarihten bu yana durumunuzda nelerin değiştiğini dosyada açıkça gösterin.</p>

<h2>6. Önceki vize ihlalleri</h2>
<p>Daha önce izin verilen süreden fazla kalmış olmak ya da vizeyi amacı dışında kullanmak, yeni başvurularda ciddi olumsuzluk yaratır. Schengen bölgesinde 2026'dan itibaren tam olarak uygulanan dijital Giriş-Çıkış Sistemi (EES) ile süre aşımları otomatik olarak kayda geçiyor.</p>

<h2>Ret aldıysanız ne yapmalı?</h2>
<p>Aynı dosyayla tekrar başvurmak genellikle aynı sonucu doğurur. Önce ret gerekçesini doğru okuyun, ardından o gerekçeyi ortadan kaldıracak somut değişiklikleri yapın. Schengen ülkelerinde ret kararına karşı ret yazısında belirtilen süre içinde itiraz da mümkündür. Ayrıntılar için <a href="{p}vize-reddi-sonrasi-basvuru/">vize reddi sonrası başvuru</a> sayfamıza bakabilirsiniz.</p>
{NOTE}
'''

# ------------------------------------------------------------------ 3
def p_bank(p, c):
    return f'''
<p>"Vize için hesabımda ne kadar para olmalı?" sorusu, danışanlarımızdan en sık duyduğumuz sorudur. Kısa cevap: çoğu ülke için herkese uygulanan tek bir sabit tutar yoktur. Konsolosluklar rakamdan çok, paranın seyahat planınızla ve gelirinizle <b>tutarlı</b> olup olmadığına bakar.</p>

<h2>Konsolosluklar aslında neye bakıyor?</h2>
{ul([
 "<b>Seyahat masraflarını karşılayabilir misiniz?</b> Konaklama, ulaşım ve günlük harcamalar için yeterli birikim.",
 "<b>Para gelirinizle uyumlu mu?</b> Maaşınızla veya şirket gelirinizle açıklanabilen bir bakiye.",
 "<b>Hesap hareketleri doğal mı?</b> Düzenli maaş girişleri ve olağan harcamalar, tek seferlik büyük yatırımlardan daha güven verir.",
 "<b>Seyahat sonrasında da yaşamınızı sürdürebilir misiniz?</b> Tüm birikimi seyahate harcayacakmış gibi görünmek olumsuz değerlendirilebilir.",
])}

<h2>Schengen ülkeleri</h2>
<p>Bazı Schengen ülkeleri kişi başı günlük asgari bir tutar belirlemiştir; bu tutarlar ülkeden ülkeye değişir ve zaman zaman güncellenir. Pratikte, kalacağınız gün sayısı ile o ülkenin günlük tutarının çarpımından fazlasını, gelirinizle uyumlu şekilde gösterebilmeniz beklenir. Başvuracağınız ülkenin güncel tutarını ön görüşmede sizinle paylaşıyoruz.</p>

<h2>İngiltere</h2>
<p>İngiltere ziyaretçi vizesinde sabit bir asgari tutar yoktur. Görevli; gelirinizi, düzenli giderlerinizi ve seyahatin maliyetini birlikte değerlendirir. Hesaba başvurudan kısa süre önce yatırılmış, kaynağı belli olmayan tutarlar ret gerekçeleri arasında sık görülür. Bu nedenle genellikle son 6 aya kadar hesap hareketi göstermek faydalıdır.</p>

<h2>Amerika</h2>
<p>ABD B1/B2 vizesinde de belirlenmiş bir tutar yoktur ve banka belgeleri her zaman istenmez; karar büyük ölçüde mülakatta verilir. Yine de maddi durumunuzu ve Türkiye'ye bağlılığınızı gösteren belgeleri yanınızda bulundurmanız önerilir.</p>

<h2>Sık yapılan hatalar</h2>
{ol([
 "Başvurudan birkaç gün önce borç alıp hesaba yatırmak ve vizeden sonra geri çekmek.",
 "Gelirle orantısız, açıklanamayan bakiye göstermek.",
 "Sadece tek bir günün bakiye yazısını sunmak; hareket dökümü göstermemek.",
 "Masrafları başkası karşılıyorsa sponsorluk yazısı ve sponsorun belgelerini eklememek.",
])}

<h2>Büyük bir para girişiniz mi var?</h2>
<p>Araç veya ev satışı, ikramiye, miras gibi meşru bir nedenle hesabınıza büyük bir tutar girdiyse sorun değildir; önemli olan kaynağını belgelemektir. Satış sözleşmesi, noter belgesi veya işveren yazısı gibi belgeleri dosyaya ekleyin.</p>

<h2>Masrafları başkası karşılıyorsa</h2>
<p>Eşiniz, ebeveyniniz veya sizi davet eden kişi masrafları üstleniyorsa; sponsorluk dilekçesi, sponsorun gelir ve banka belgeleri ve aranızdaki bağı gösteren belge (nüfus kayıt örneği gibi) sunulur.</p>
{NOTE}
'''

# ------------------------------------------------------------------ 4
def p_us_interview(p, c):
    return f'''
<p>Amerika B1/B2 vizesinde kararın büyük kısmı, konsolosluk görevlisiyle yapılan birkaç dakikalık mülakatta verilir. İyi hazırlanmış bir başvuru sahibi bile heyecan nedeniyle tutarsız cevaplar verebilir. Bu rehberde mülakatta sık sorulan soruları, görevlinin neyi değerlendirdiğini ve hazırlık önerilerimizi bulabilirsiniz.</p>

<h2>Görevli neyi değerlendirir?</h2>
<p>ABD göçmenlik kanununa göre her başvuru sahibi, aksini gösterene kadar ABD'ye yerleşmek niyetinde kabul edilir. Görevlinin cevabını aradığı temel soru şudur: <b>Bu kişinin seyahat amacı gerçek mi ve seyahat sonunda Türkiye'ye dönecek mi?</b> Bu nedenle mülakatta iş, aile, eğitim ve mal varlığı gibi Türkiye'ye bağlarınız öne çıkar.</p>

<h2>Sık sorulan sorular</h2>
{ul([
 "Amerika'ya neden gitmek istiyorsunuz?",
 "Ne kadar kalacaksınız, nerede konaklayacaksınız?",
 "Amerika'da tanıdığınız veya akrabanız var mı?",
 "Ne iş yapıyorsunuz, ne kadar süredir bu işte çalışıyorsunuz?",
 "Aylık geliriniz ne kadar? Seyahat masraflarını kim karşılayacak?",
 "Evli misiniz, çocuğunuz var mı?",
 "Daha önce yurt dışına çıktınız mı? Hangi ülkelere?",
 "Daha önce ABD vizesi başvurusunda bulundunuz mu?",
])}

<h2>Mülakat ipuçları</h2>
{ol([
 "<b>DS-160 formunuzu ezbere bilin.</b> Mülakattaki her cevap, formdaki bilgilerle birebir örtüşmelidir.",
 "<b>Kısa ve net cevap verin.</b> Soruyu cevaplayın, gereksiz detay ve uzun açıklamalardan kaçının.",
 "<b>Dürüst olun.</b> Bilmediğiniz bir şeyi uydurmayın; yanlış beyan kalıcı sorunlara yol açabilir.",
 "<b>Belgelerinizi düzenli taşıyın.</b> Görevli istemedikçe belge uzatmayın, ama istendiğinde hemen bulabileceğiniz şekilde hazır tutun.",
 "<b>Seyahat planınızı bilin.</b> Nereye, ne zaman, ne kadar süreyle gideceğinizi rahatça anlatabilmelisiniz.",
 "<b>Ezberlenmiş cevaplar vermeyin.</b> Doğal ve samimi bir konuşma, kalıp cümlelerden daha ikna edicidir.",
])}

<h2>Yanınızda bulundurmanız gerekenler</h2>
{ul([
 "Geçerli pasaport ve varsa eski pasaportlar",
 "DS-160 onay sayfası ve randevu onay belgesi",
 "Harç ödeme dekontu",
 "Çalışma durumunu ve gelirinizi gösteren belgeler",
 "Türkiye'ye bağlılığınızı gösteren belgeler (tapu, şirket belgeleri, öğrenci belgesi vb.)",
])}

<h2>2025'ten bu yana neler değişti?</h2>
<p>ABD Dışişleri Bakanlığı, Eylül 2025'ten itibaren mülakat muafiyetinin kapsamını önemli ölçüde daralttı. 14 yaş altı çocuklar ve 79 yaş üstü başvuru sahipleri de dahil olmak üzere çoğu göçmen olmayan vize başvurusu için yüz yüze mülakat artık zorunlu. Muafiyet; diplomatik vizeler gibi sınırlı kategorilerde ve belirli şartlarla, süresi yakın zamanda dolmuş B1/B2 vizesini yenileyen yetişkinlerde uygulanabiliyor. Ayrıca başvuruların, vatandaşı olduğunuz veya yasal olarak ikamet ettiğiniz ülkedeki ABD temsilciliğinde yapılması gerekiyor. Mülakat bekleme süreleri dönemsel olarak uzun olabildiğinden, seyahat planınızdan olabildiğince önce başvurmanızı öneririz.</p>

<h2>Reddedilirseniz</h2>
<p>B1/B2 retleri genellikle 214(b) maddesine dayanır ve bu ret türünde itiraz yolu yoktur. Ancak durumunuzda anlamlı bir değişiklik olduğunda (yeni iş, gelir artışı, seyahat geçmişi vb.) yeniden başvurabilirsiniz. Ayrıntılar için <a href="{p}amerika-vizesi/">Amerika vizesi</a> sayfamıza göz atın.</p>
{NOTE}
'''

POSTS = [
    dict(slug="schengen-vizesi-icin-gerekli-belgeler",
         title="Schengen Vizesi İçin Gerekli Belgeler: 2026 Kontrol Listesi | getvisa365",
         h1="Schengen Vizesi İçin Gerekli Belgeler: 2026 Kontrol Listesi",
         desc="Schengen vizesi başvurusu için gerekli belgeler: pasaport, sigorta, banka dökümü, çalışma durumuna göre ek evraklar, çocuklar için muvafakatname ve sık yapılan hatalar.",
         lead="Türkiye'den yapılan turistik ve ticari Schengen başvuruları için eksiksiz belge listesi ve sık yapılan hatalar.",
         date="2026-12-16", read="6 dk", body=p_schengen_docs,
         faq=[("Schengen vizesi için seyahat sigortası kaç euro olmalı?","Tüm Schengen ülkelerinde geçerli, en az 30.000 € teminatlı ve seyahat tarihlerinizin tamamını kapsayan bir seyahat sağlık sigortası gerekir."),
              ("Schengen vizesi için uçak bileti almak zorunlu mu?","Genellikle hayır. Vize çıkmadan bilet satın almak yerine gidiş-dönüş uçuş rezervasyonu sunmanız yeterlidir."),
              ("Banka dökümü kaç aylık olmalı?","Çoğu konsolosluk son 3 aya ait hesap dökümü ister; bazı durumlarda daha uzun süreli döküm faydalı olabilir.")]),
    dict(slug="vize-reddi-nedenleri",
         title="Vize Reddinin En Sık 6 Nedeni ve Nasıl Önlenir? | getvisa365",
         h1="Vize Reddinin En Sık 6 Nedeni ve Nasıl Önlenir?",
         desc="Schengen, İngiltere ve Amerika vize retlerinin en yaygın nedenleri: geri dönüş niyeti, maddi yetersizlik, eksik belge, yanlış beyan. Her biri için önleme önerileri.",
         lead="Ret gerekçelerinin çoğu, başvurudan önce dosyanın doğru hazırlanmasıyla önlenebilir. İşte en yaygın 6 neden ve çözümleri.",
         date="2026-12-16", read="5 dk", body=p_refusal,
         faq=[("Vize reddi aldıktan sonra tekrar başvurabilir miyim?","Çoğu durumda evet. Ancak ret gerekçesini ortadan kaldıracak bir değişiklik yapmadan aynı dosyayla başvurmak genellikle aynı sonucu doğurur."),
              ("Önceki vize reddini formda belirtmem gerekir mi?","Evet. Önceki retleri gizlemek yanlış beyan sayılabilir ve sonraki başvurularda ciddi sorunlara yol açabilir.")]),
    dict(slug="vize-icin-banka-hesabinda-ne-kadar-para-olmali",
         title="Vize İçin Banka Hesabında Ne Kadar Para Olmalı? | getvisa365",
         h1="Vize İçin Banka Hesabında Ne Kadar Para Olmalı?",
         desc="Schengen, İngiltere ve Amerika vizesi için banka hesabında ne kadar para olmalı? Konsoloslukların baktığı kriterler, sık yapılan hatalar ve sponsorlu başvurular.",
         lead="Konsolosluklar rakamdan çok tutarlılığa bakar. Hesap dökümünüzü güçlü kılmanın yolları.",
         date="2026-12-16", read="5 dk", body=p_bank,
         faq=[("Vize başvurusundan önce hesaba para yatırmak sorun olur mu?","Kaynağı açıklanamayan ve gelirinizle orantısız ani yatırımlar şüphe uyandırabilir. Meşru bir kaynak varsa (satış, ikramiye vb.) bunu belgeleyin."),
              ("İngiltere vizesi için asgari bir tutar var mı?","Ziyaretçi vizesinde sabit bir asgari tutar yoktur; gelir, giderler ve seyahat maliyeti birlikte değerlendirilir.")]),
    dict(slug="amerika-vize-mulakati-sorulari",
         title="Amerika Vize Mülakatı: Sık Sorulan Sorular ve İpuçları | getvisa365",
         h1="Amerika Vize Mülakatı: Sık Sorulan Sorular ve İpuçları",
         desc="ABD B1/B2 vize mülakatında sorulan sorular, görevlinin değerlendirdiği kriterler, mülakat ipuçları, yanınızda bulundurmanız gereken belgeler ve 2025 sonrası değişiklikler.",
         lead="Kararın büyük kısmı birkaç dakikalık mülakatta verilir. Sık sorulan sorular ve hazırlık önerileri.",
         date="2026-12-16", read="6 dk", body=p_us_interview,
         faq=[("Amerika vize mülakatı ne kadar sürer?","Mülakat genellikle birkaç dakika sürer. Bu nedenle kısa, net ve DS-160 formuyla tutarlı cevaplar vermek önemlidir."),
              ("Çocuklar da mülakata girmek zorunda mı?","Eylül 2025'ten itibaren 14 yaş altı çocuklar da dahil olmak üzere çoğu başvuru sahibi için yüz yüze mülakat zorunlu hale geldi; yalnızca sınırlı istisnalar bulunuyor.")]),
]
