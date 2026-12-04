#!/usr/bin/env python3
"""Fizyo360 herkese açık bilgi sitesi (GitHub Pages). Çalıştır: python3 build.py"""
import pathlib

ROOT = pathlib.Path(__file__).parent
NAME = "Fizyo360 Fizyoterapist &amp; Pilates Eğitim Salonu"
MAIL = "fizyo360bursa@gmail.com"
CITY = "Merkez / Bursa"
UPDATED = "5 Aralık 2026"

CSS = """*{box-sizing:border-box}body{font:16px/1.7 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;background:#f8f7ef;color:#153e3b;margin:0;padding:20px}
main{max-width:680px;margin:16px auto}header{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header img{width:160px;height:auto}nav a{margin-left:14px;font-size:15px}h1{font-size:30px;font-weight:600;line-height:1.2;margin:32px 0 8px}
h2{font-size:19px;font-weight:600;margin:26px 0 6px}.card{background:#fff;border:1px solid #dce2d5;border-radius:18px;padding:20px 22px;margin:18px 0}
a{color:#197627}.button{display:block;background:#198c24;color:#fff;padding:14px 18px;border-radius:14px;text-decoration:none;text-align:center;margin:14px 0;font-weight:600}
small,.muted{color:#607057}li{margin:8px 0}footer{margin:36px 0 12px;font-size:14px;color:#607057}table{border-collapse:collapse;width:100%}td,th{border-bottom:1px solid #e3e8dc;padding:8px 6px;text-align:left;vertical-align:top;font-size:15px}"""


def page(path, title, body):
    depth = path.count("/")
    up = "../" * depth
    html = f"""<!doctype html><html lang="tr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · Fizyo360</title><meta name="description" content="{title} – Fizyo360 mobil uygulaması"><style>{CSS}</style></head><body><main>
<header><a href="{up}./"><img src="{up}assets/logo.png" alt="Fizyo360"></a><nav><a href="{up}gizlilik/">Gizlilik</a><a href="{up}hesap-silme/">Hesap silme</a><a href="{up}destek/">Destek</a></nav></header>
{body}
<footer>{NAME} · {CITY} · <a href="mailto:{MAIL}">{MAIL}</a></footer></main></body></html>
"""
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


page("", "Fizyo360", f"""<h1>Fizyo360</h1>
<p>Fizyo360, {NAME} üyeleri ve eğitmenleri için ders planlama, yoklama, gelişim takibi ve bildirim uygulamasıdır. Üyelik stüdyo onayıyla açılır.</p>
<div class="card"><h2>Bilgi sayfaları</h2><ul>
<li><a href="gizlilik/">Gizlilik politikası ve KVKK aydınlatma metni</a></li>
<li><a href="hesap-silme/">Hesabını ve verilerini silme</a></li>
<li><a href="destek/">Destek ve iletişim</a></li></ul></div>""")

page("gizlilik", "Gizlilik Politikası", f"""<h1>Gizlilik Politikası ve KVKK Aydınlatma Metni</h1>
<p class="muted">Son güncelleme: {UPDATED}</p>
<p>Bu metin, Fizyo360 mobil uygulamasını ve web uygulamasını kullanırken kişisel verilerinin nasıl işlendiğini 6698 sayılı Kişisel Verilerin Korunması Kanunu (KVKK) kapsamında açıklar.</p>

<h2>1. Veri sorumlusu</h2>
<p>{NAME}<br>{CITY}<br>E-posta: <a href="mailto:{MAIL}">{MAIL}</a></p>

<h2>2. İşlenen veriler</h2>
<table><tr><th>Veri</th><th>Örnek</th></tr>
<tr><td>Kimlik ve iletişim</td><td>Ad-soyad, e-posta, telefon</td></tr>
<tr><td>Üyelik ve ders</td><td>Ders tercihi, ders talepleri, katılım (yoklama), haftalık/aylık planlar</td></tr>
<tr><td>Ödeme kayıtları</td><td>Eğitmenin girdiği ödeme tutarı ve tarihi. Uygulama kart bilgisi almaz ve ödeme tahsil etmez.</td></tr>
<tr><td>Gelişim bilgileri</td><td>Ölçümler, gelişim fotoğrafları ve eğitmen notları. Bu kayıtlar sağlık bilgisi niteliği taşıyabilir.</td></tr>
<tr><td>Profil fotoğrafı</td><td>Yüklemeyi seçersen</td></tr>
<tr><td>Hesap güvenliği</td><td>Giriş e-postası ve şifrelenmiş oturum bilgileri. Parolan açık metin olarak saklanmaz.</td></tr>
<tr><td>Cihaz bildirimi</td><td>Telefon bildirimlerini açarsan cihazına ait bildirim kimliği (token) ve platform (Android/iOS)</td></tr></table>
<p>Uygulama reklam göstermez, konum bilgisi toplamaz, kişisel verileri satmaz ve üçüncü taraf reklam ya da analiz araçlarıyla paylaşmaz.</p>

<h2>3. İşleme amaçları ve hukuki sebepler</h2>
<ul>
<li>Üyeliğin oluşturulması, ders planlama, yoklama ve ödeme kaydı: sözleşmenin kurulması ve ifası (KVKK m.5/2-c).</li>
<li>Ders onayı, iptali ve yeni ders duyurusu bildirimleri: sözleşmenin ifası ve meşru menfaat (m.5/2-c, f). Telefon bildirimlerini istediğin zaman kapatabilirsin.</li>
<li>Ölçüm, gelişim fotoğrafı ve sağlıkla ilgili notlar: açık rızan (m.6). Bu kayıtları eklemek isteğe bağlıdır.</li>
<li>Hesap güvenliği ve yasal yükümlülükler: hukuki yükümlülük ve meşru menfaat (m.5/2-ç, f).</li></ul>

<h2>4. Kimler erişebilir?</h2>
<p>Kendi kayıtlarını sen ve stüdyonun yetkili eğitmenleri görebilir. Diğer üyeler senin ölçüm, fotoğraf, ödeme veya not kayıtlarını göremez. Eğitmenin profil fotoğrafı aktif üyelere gösterilir.</p>

<h2>5. Hizmet sağlayıcılar ve yurt dışına aktarım</h2>
<ul>
<li><strong>Supabase</strong> (veritabanı, giriş ve dosya depolama): Veriler Avrupa Birliği'nde, İrlanda'daki sunucularda saklanır.</li>
<li><strong>Google Firebase Cloud Messaging</strong> (telefon bildirimi iletimi): Yalnızca cihaz bildirim kimliği ve kısa bildirim metni iletilir. Kilit ekranına ayrıntılı ölçüm, ödeme veya üye bilgisi gönderilmez.</li>
<li><strong>Apple Push Notification Service</strong> (iPhone bildirimleri, iOS sürümünde).</li></ul>
<p>Bu hizmetler yurt dışında bulunduğundan kişisel veriler KVKK m.9 kapsamında yurt dışına aktarılır. Aktarım yalnızca yukarıdaki hizmetin sunulması için yapılır.</p>

<h2>6. Saklama süresi</h2>
<p>Veriler üyeliğin süresince saklanır. Hesabını kalıcı olarak sildiğinde giriş hesabın, profil ve üyelik bilgilerin, ders kayıtların, ölçümlerin, fotoğrafların, notların, ödeme kayıtların ve cihaz bildirim bağlantıların silinir. Yasal saklama yükümlülüğü bulunan kayıtlar yalnızca o süre boyunca tutulur.</p>

<h2>7. Güvenlik</h2>
<p>Veriler şifreli bağlantı (HTTPS) üzerinden iletilir. Her kullanıcı yalnızca yetkili olduğu kayıtlara erişebilir; bu kural veritabanı düzeyinde uygulanır. Gelişim fotoğrafları herkese açık bağlantıyla paylaşılmaz.</p>

<h2>8. Hakların</h2>
<p>KVKK m.11 uyarınca verilerinin işlenip işlenmediğini öğrenme, bilgi isteme, düzeltilmesini veya silinmesini isteme, aktarıldığı tarafları öğrenme, itiraz etme ve zararın giderilmesini talep etme hakların vardır. Uygulamadan kişisel kayıt özetini indirebilir ve hesabını silebilirsin (<a href="../hesap-silme/">hesap silme adımları</a>). Diğer talepler için <a href="mailto:{MAIL}">{MAIL}</a> adresine yazabilirsin. Başvurular en geç 30 gün içinde yanıtlanır.</p>

<h2>9. Değişiklikler</h2>
<p>Bu metin güncellendiğinde yeni sürüm bu sayfada yayınlanır ve üst kısımdaki tarih değişir.</p>""")

page("hesap-silme", "Hesap Silme", f"""<h1>Hesabını ve verilerini silme</h1>
<p>Fizyo360 hesabını ve ona bağlı verileri iki yoldan silebilirsin.</p>
<div class="card"><h2>A. Uygulama içinden</h2><ol>
<li>Uygulamada hesabınla giriş yap, <strong>Profil → Hesap ve veri işlemlerim</strong> bölümünü aç.</li>
<li>İstersen önce <strong>Kayıt özetimi indir</strong> ile verilerinin bir kopyasını al.</li>
<li><strong>Hesabımı silme talebi</strong> bölümünden talebini oluştur.</li>
<li>Talep kartındaki <strong>Hesabımı kalıcı olarak sil</strong> düğmesine bas; onay metnini ve güncel parolanı gir.</li>
<li>"Tamamlandı" mesajını gördüğünde silme bitmiştir.</li></ol></div>
<div class="card"><h2>B. Uygulamaya giremiyorsan e-postayla</h2>
<p>Hesabında kayıtlı e-posta adresinden, konu satırına <strong>"Hesap silme talebi"</strong> yazarak <a href="mailto:{MAIL}?subject=Hesap%20silme%20talebi">{MAIL}</a> adresine yaz. Talebin kimliğin doğrulandıktan sonra en geç 30 gün içinde tamamlanır ve sana e-postayla bilgi verilir.</p>
<a class="button" href="mailto:{MAIL}?subject=Hesap%20silme%20talebi">E-postayla silme talebi gönder</a></div>
<h2>Neler silinir?</h2>
<p>Giriş hesabın, profil ve üyelik bilgilerin, ders talepleri ve yoklama kayıtların, ölçümlerin, gelişim ve profil fotoğrafların, sana ait notlar, ödeme kayıtların ve cihaz bildirim bağlantıların kalıcı olarak silinir. Diğer üyelerin kayıtları etkilenmez.</p>
<h2>Saklanan bir şey var mı?</h2>
<p>Yasal bir saklama yükümlülüğü yoksa hiçbir kişisel kayıt tutulmaz. Kalıcı silme geri alınamaz.</p>""")

page("destek", "Destek", f"""<h1>Destek ve iletişim</h1>
<p>Üyelik, ders planlama, bildirimler veya hesabınla ilgili her konuda bize ulaşabilirsin.</p>
<div class="card"><h2>{NAME}</h2><p>{CITY}</p>
<a class="button" href="mailto:{MAIL}?subject=Fizyo360%20Destek">E-posta ile yaz</a><p>{MAIL}</p>
<small>Mesajında sorunu ve kullandığın cihazı (Android/iPhone) belirt. Parolanı veya doğrulama kodlarını asla paylaşma.</small></div>
<h2>Sık sorulanlar</h2>
<p><strong>Üyeliğim neden hemen açılmadı?</strong><br>Yeni üyelikler eğitmen onayıyla açılır. Onaylandığında giriş yapabilirsin.</p>
<p><strong>Parolamı unuttum.</strong><br>Giriş ekranındaki "Parolamı unuttum" bağlantısıyla e-postana yenileme bağlantısı gönderebilirsin.</p>
<p><strong>Bildirim gelmiyor.</strong><br>Profil → Telefon bildirimleri bölümünden bildirimleri aç ve telefon ayarlarında Fizyo360'a izin ver.</p>""")

(ROOT / ".nojekyll").write_text("")
print("ok")
