# How Healthy web sitesi: proje belgesi

How Healthy iOS uygulamasının (ayrı repo: `../how-healthy`) tanıtım, destek ve gizlilik sayfaları. GitHub Pages ile yayınlanacak.
Gridkind sitesinden (`../gridkind-website`) uyarlandı: aynı tek betikli üretim, aynı iki dil düzeni, aynı gizlilik ayrıştırıcısı;
rehber sayfası, ipucu demosu ve teknik/seviye verisi yok (yerine ana sayfada "Nasıl çalışır?" bölümü). Görünüm uygulamanın kendi
paletinden. Bu belge siteyi sıfırdan bugünkü haline getirecek kadar eksiksiz tutulur; her değişiklik aynı turda buraya işlenir.

> **Son güncelleme:** 18 Aralık 2026 (repo oluşturuldu, push edildi, Pages açıldı; site yayında).

## Yayın

**Durum: yayında (18 Ara 2026).** Repo oluşturuldu, ilk commit push edildi, Pages `main` / `/ (root)` kaynağıyla açıldı;
altı sayfa ve `assets/style.css` 200 dönüyor.

- Repo: `https://github.com/git-muhammedunal/how-healthy-website`, **public** (ücretsiz hesapta Pages yalnız public
  repodan yayınlanır; uygulamanın kodu kendi reposunda kalır). Dal `main`.
- Kurulumda izlenen adımlar (yeniden kurmak için): GitHub'da boş public repo oluştur (README/.gitignore/lisans yok); klasörde `git add -A && git commit -m "Initial site" && git branch -M main &&
  git remote add origin https://github.com/git-muhammedunal/how-healthy-website.git && git push -u origin main`; sonra
  Settings → Pages → Source "Deploy from a branch" → `main` / `/ (root)`.
- Adresler (App Store Connect'te İngilizce yerelleştirmeye İngilizce, Türkçeye Türkçe adres girilir):

| Ne | İngilizce | Türkçe |
|---|---|---|
| Ana sayfa (Marketing URL) | `https://git-muhammedunal.github.io/how-healthy-website/` | `…/how-healthy-website/tr/` |
| Destek (Support URL) | `…/support.html` | `…/tr/support.html` |
| Gizlilik (Privacy Policy URL) | `…/privacy.html` | `…/tr/privacy.html` |

- `.nojekyll`: Jekyll kapalı. `.gitignore`: `.DS_Store`.
- Önbellek: Pages `max-age=600` verir. `style.css` ve `site.js` bağlantılarında sürüm eki var (`?v=1`); biri değişince
  `tools/build.py`'deki `CSS_VERSION` bir artırılır ve betik çalıştırılır.
- Derleme sunucusu yok; düz HTML + tek CSS + tek JS.

## Üretim (`tools/build.py`)

Altı HTML dosyası tek betikten üretilir; **HTML elle düzenlenmez**:

```sh
python3 -I tools/build.py                       # varsayılan kaynak ../how-healthy/docs/12-privacy.md
python3 -I tools/build.py <yol>/12-privacy.md   # başka yerdeki kaynakla
```

- Sayfa metinleri betikteki `INDEX` ve `SUPPORT` sözlüklerinde (her biri `en` ve `tr`); ortak üst çubuk ve alt bilgi `page()`
  işlevinde, arayüz sözcükleri `UI`'da.
- **Gizlilik metni** elle yazılmaz: uygulama reposundaki `docs/12-privacy.md`'nin §12.2 (Türkçe) ve §12.3 (İngilizce) alıntı
  bloklarından birebir alınır (Gridkind ile aynı ayrıştırıcı): ilk satırdan başlık ve tarih, `**N. Başlık.**` → `<h2>`, `• ` →
  liste, satır ortasındaki ` • ` öncesi paragraf sonrası liste, boş satır → paragraf sonu, art arda satırlar → `<br>`, `**…**` →
  `<strong>`, `https://…` → bağlantı, e-posta → `mailto:`. Uygulamada gizlilik metni değişince betik yeniden çalıştırılır.
  Her dilde 11 bölüm çıkar.
- **Metinlerin kaynağı:** uygulamanın `project.md` §1-2 (ürün), `docs/07-features.md` §7.12 (Alerjenlerim) ve §7.14 (Free/Pro), `docs/12-privacy.md`.
  Bunlar değişince betikteki metin elle güncellenir. Fiyat yazılmaz (ülkeye göre değişir). Sağlık iddiası ve "sağlıklı/sağlıksız"
  hükmü yok; "etikette görülmeyen alerjen içermediği anlamına gelmez" notu hem ana sayfada hem destekte.
- Her sayfada `hreflang` (en, tr, x-default); mutlak adres tabanı `BASE`.

## Dosya yapısı

```
index.html, support.html, privacy.html          İngilizce (üretilir)
tr/index.html, tr/support.html, tr/privacy.html Türkçe (üretilir)
assets/style.css            ortak stil (elle yazılır; açık/koyu prefers-color-scheme)
assets/site.js              levhaların belirmesi (elle yazılır)
assets/logo.png             512 px, uygulamanın AppIcon.png'sinden (sips)
assets/apple-touch-icon.png 180 px, aynı kaynaktan
assets/favicon.png          64 px, aynı kaynaktan
assets/brand-logo.png       uygulamanın BrandLogo görseli (açık), ana sayfa girişinde
assets/brand-logo-dark.png  BrandLogo-Dark (koyu görünüm için <picture>)
tools/build.py              site üretici
.nojekyll, .gitignore, README.md, project.md
```

## İçerik

- **İletişim:** `muhammedunal.dev@gmail.com`.
- **Ana sayfa:** giriş (uygulama ikonu, "How Healthy", slogan, pasif "Coming soon to the App Store" / "Yakında App Store'da" etiketi;
  App Store kimliği alınınca bağlantı olur; yanda BrandLogo telefon çizimi), "How it works / Nasıl çalışır?" (Scan, Check,
  Understand: üç adım), altı özellik levhası (içindekiler ve katkılar, alerjen uyarıları, besin seviyeleri, Alerjenlerim,
  karşılaştırma, geçmiş), Free ve Pro levhaları (Free: sınırsız tarama ve tam analiz, Alerjenlerim, 15 ürün geçmiş, 2 ürün
  karşılaştırma; Pro: tek seferlik, sınırsız geçmiş, 4 ürün karşılaştırma, yapay zekâ özeti; reklam yok), "Honest by design"
  levhası, gereksinimler (iOS/iPadOS 26).
- **Destek:** e-posta kutusu + 8 soru (ücretsiz mi, satın alım geri yükleme: Ayarlar → How Healthy Pro → Satın alımları geri yükle /
  Restore Purchases, neden "bilinmiyor", alerjen notu, internetsiz çalışma, veri gönderimi, veri silme, cihazlar).
- **Gizlilik:** uygulamanın §12.2/§12.3 metni, 11 bölüm.

## Görünüm

Uygulamanın defter kağıdı görünümü (uygulama docs/06 §6.1); renkler `Assets.xcassets` renk setlerinden. Açık/koyu
`prefers-color-scheme` ile.

| Rol | Açık | Koyu |
|---|---|---|
| Zemin (`BrandBackground`) + nokta ızgarası (22 px, 2 px nokta) | `#F5F0E1`, nokta `#E2D8BE` | `#121A15`, nokta `#1E2A23` |
| Levha yüzü (`BrandSurface`), kalınlık, çizgi | `#FFFDF7`, `#DCCFAF`, `#D9CFB4` | `#1E2A23`, `#0A100C`, `#2C3B32` |
| Vurgu mint (`AccentColor`), kalınlık | `#277A4D`, `#1A5535` | `#5EC988`, `#3A8F5E` |
| Düğme yazısı (`OnAccent`) | `#FFFFFF` | `#0E1F15` |
| Kehribar (`BrandAmber`), bal düğmesi yüz/kalınlık/yazı | `#C27C12`, `#F2B84B`/`#B9861F`/`#3D2A05` | `#F0B455`, `#E5A33A`/`#8F6418`/`#2A1C03` |
| Koyu yeşil çizgi (logo mürekkebi) | `#2E4A3A` | `#CFE8D8` |

- Kalın düğme ve levha (yüz + altında kalınlık + yumuşak gölge), yuvarlak yazı tipi (`ui-rounded`), içerik en çok 1000 px,
  metin sayfaları 800 px. Mor/mavi gradyan, parıltı, neon yok; tek gradyan renkli düğme yüzündeki hafif beyaz üst.
- Levhalar kaydıkça alttan belirir (`.rise`); "hareketi azalt"ta belirme yok.
- Sitede uzun tire (—) kullanılmaz.

## Yapılacaklar

- App Store Connect'e Privacy Policy, Support ve Marketing adreslerini girmek (kullanıcı).
- App Store bağlantısı: yayından sonra pasif etiket gerçek bağlantı olur.
- Ekran görüntüsü şeridi: App Store görselleri hazır olunca Gridkind'deki gibi eklenebilir.
- Uygulamada Pro satın alma henüz kodlanmadı (uygulama §15); site Pro'yu planlanan haliyle anlatır, yayından önce uygulamayla eşleştir.

## Karar kaydı

- **18 Ara 2026:** site kuruldu (koordinatör isteği). Gridkind düzeni korundu; rehber sayfası ve demo çıkarıldı, ana sayfada
  basit "Nasıl çalışır?" bölümü. Gridkind'in sabit koyu masa görünümü yerine uygulamanın krem/mint paleti ve prefers-color-scheme
  ile koyu mod. Fiyat yazılmadı. Ekran görüntüsü şeridi bu turda yok.
- **18 Ara 2026:** yayınlandı. Kayıtlı git kimliği (ince ayarlı token) repo oluşturmaya ve Pages API'sine yetkili değil (403);
  repo ve Pages ayarı tarayıcıdan (github.com/new, Settings → Pages) yapıldı, push git kimliğiyle. Sonraki güncellemeler
  yalnız `git push` ister; Pages kendiliğinden yeniden yayınlar.
