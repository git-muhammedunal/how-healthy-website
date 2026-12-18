"""How Healthy sitesini üretir: İngilizce sayfalar kökte, Türkçe sayfalar tr/ altında.

Kullanım (sitenin kökünden):
    python3 -I tools/build.py [../how-healthy/docs/12-privacy.md]

Sayfa metinleri aşağıdaki sözlüklerdedir (INDEX, SUPPORT). Gizlilik politikasının metni elle yazılmaz: uygulama
reposundaki docs/12-privacy.md'nin §12.2 (Türkçe) ve §12.3 (İngilizce) alıntı bloklarından birebir üretilir.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRIVACY_SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "how-healthy" / "docs" / "12-privacy.md"
EMAIL = "muhammedunal.dev@gmail.com"
BASE = "https://git-muhammedunal.github.io/how-healthy-website/"
CSS_VERSION = "1"  # style.css ya da site.js değişince bir artır (Pages önbelleği 10 dk)
YEAR = "2026"

# ---------------------------------------------------------------- metinler

UI = {
    "en": {"other": "tr", "other_label": "TR", "other_title": "Türkçe",
           "home": "Home", "support": "Support", "privacy": "Privacy"},
    "tr": {"other": "en", "other_label": "EN", "other_title": "English",
           "home": "Ana sayfa", "support": "Destek", "privacy": "Gizlilik"},
}

# Metinler uygulamanın project.md §1-2, docs/07 §7.12 ve §7.14, docs/12 belgelerinden uyarlandı.
INDEX = {
    "en": {
        "title": "How Healthy: Scan. Understand. Choose Better.",
        "description": "How Healthy reads the ingredient list and nutrition label of a food product on your iPhone or iPad, offline and privately.",
        "tagline": "Scan the label of a food product and see what is in it. Offline and private.",
        "cta": "Coming soon to the App Store",
        "how_h": "How it works",
        "how_p": "Three steps, all on your device.",
        "steps": [
            ("Scan", "Point the camera at the ingredient list and the nutrition table, or pick photos from your library."),
            ("Check", "The text is read on your device. If a word was read wrong, you can correct it before the analysis."),
            ("Understand", "See the ingredients and additives, allergen warnings and nutrient levels, each with its source."),
        ],
        "cards": [
            ("Ingredients and additives", "Every ingredient and additive found on the label is listed, with a short explanation."),
            ("Allergen warnings", "Contains and may contain warnings, following the rules of the country you choose."),
            ("Nutrient levels", "Fat, saturated fat, sugar and salt shown as low, medium or high, with the source of each threshold."),
            ("My allergens", "Tick the allergens you avoid and they are shown at the top of every analysis. The list stays on your device."),
            ("Compare products", "Put products side by side to see how their nutrient levels and ingredients differ."),
            ("History", "Products you scan are saved on your device, so you can open them again later."),
        ],
        "plans_h": "Free and Pro",
        "plans": [
            ("Free", ["Unlimited scanning and full analysis", "My allergens", "Up to 15 saved products", "Compare 2 products"]),
            ("How Healthy Pro", ["One-time purchase, no subscription", "Unlimited history", "Compare up to 4 products", "AI summary of an analysis in plain language"]),
        ],
        "plans_note": "Everything about understanding a single product, including allergen warnings and nutrient levels, is free. There are no ads.",
        "honest_h": "Honest by design",
        "honest_p": "When a value cannot be read from the label, How Healthy shows it as unknown instead of guessing. An allergen that is not detected on the label does not mean the product is free of it. The app gives no medical advice and does not rate products as good or bad. If you have an allergy, always check the packaging yourself.",
        "req_h": "Requirements",
        "req_p": "iPhone or iPad with iOS 26 or iPadOS 26 or later. No account needed.",
    },
    "tr": {
        "title": "How Healthy: Tara. Anla. Daha İyi Seç.",
        "description": "How Healthy, iPhone ve iPad'inizde bir gıda ürününün içindekiler listesini ve besin değeri tablosunu okur; internetsiz ve gizli çalışır.",
        "tagline": "Bir gıda ürününün etiketini tara, içinde ne olduğunu gör. İnternetsiz ve gizli.",
        "cta": "Yakında App Store'da",
        "how_h": "Nasıl çalışır?",
        "how_p": "Üç adım, hepsi cihazında.",
        "steps": [
            ("Tara", "Kamerayı içindekiler listesine ve besin değeri tablosuna tut ya da kitaplığından fotoğraf seç."),
            ("Kontrol et", "Metin cihazında okunur. Yanlış okunan bir kelime olursa analizden önce düzeltebilirsin."),
            ("Anla", "İçindekileri ve katkı maddelerini, alerjen uyarılarını ve besin seviyelerini kaynaklarıyla gör."),
        ],
        "cards": [
            ("İçindekiler ve katkı maddeleri", "Etiketteki her içerik ve katkı maddesi kısa bir açıklamayla listelenir."),
            ("Alerjen uyarıları", "İçerir ve içerebilir uyarıları, seçtiğin ülkenin kurallarına göre gösterilir."),
            ("Besin seviyeleri", "Yağ, doymuş yağ, şeker ve tuz düşük, orta ya da yüksek olarak, her eşiğin kaynağıyla birlikte gösterilir."),
            ("Alerjenlerim", "Kaçındığın alerjenleri işaretle; her analizin en üstünde gösterilsin. Liste yalnız cihazında kalır."),
            ("Ürün karşılaştırma", "Ürünleri yan yana koyup besin seviyelerinin ve içeriklerin nasıl farklılaştığını gör."),
            ("Geçmiş", "Taradığın ürünler cihazında saklanır; sonra tekrar açabilirsin."),
        ],
        "plans_h": "Ücretsiz ve Pro",
        "plans": [
            ("Ücretsiz", ["Sınırsız tarama ve tam analiz", "Alerjenlerim", "15 ürüne kadar geçmiş", "2 ürün karşılaştırma"]),
            ("How Healthy Pro", ["Tek seferlik satın alma, abonelik yok", "Sınırsız geçmiş", "4 ürüne kadar karşılaştırma", "Analizin sade bir dille yapay zekâ özeti"]),
        ],
        "plans_note": "Tek bir ürünü anlamakla ilgili her şey, alerjen uyarıları ve besin seviyeleri dahil, ücretsizdir. Reklam yoktur.",
        "honest_h": "Dürüst olacak şekilde tasarlandı",
        "honest_p": "Etiketten okunamayan bir değer varsa How Healthy tahmin yürütmez, \"bilinmiyor\" olarak gösterir. Etikette görülmeyen bir alerjen, ürünün onu içermediği anlamına gelmez. Uygulama tıbbi tavsiye vermez ve ürünlere iyi ya da kötü diye not vermez. Alerjiniz varsa ürün ambalajını her zaman kendiniz kontrol edin.",
        "req_h": "Gereksinimler",
        "req_p": "iOS 26 ya da iPadOS 26 veya üzeri iPhone ve iPad. Hesap gerekmez.",
    },
}

SUPPORT = {
    "en": {
        "title": "How Healthy Support",
        "description": "Support, contact and frequently asked questions for How Healthy.",
        "mark": "Support", "h1": "How Healthy Support",
        "meta": "Questions, ideas or a bug to report? Write to us.",
        "reply": "We usually reply within a few days.",
        "faq_h": "Frequently asked questions",
        "faq": [
            ("Is How Healthy free?", "Scanning and the full analysis are free and unlimited, and so is My allergens. The free version saves up to 15 products and compares 2. How Healthy Pro is a one-time purchase, not a subscription: unlimited history, comparing up to 4 products and the AI summary."),
            ("How do I restore my purchase?", "Open Settings in the app, go to How Healthy Pro and tap Restore Purchases (in the Turkish interface: Satın alımları geri yükle). Use the same Apple Account you bought with."),
            ("Why does a value show as unknown?", "The app only shows what it could read from the label. If a nutrition value or an ingredient could not be read, or the photo was blurry or at an angle, it says unknown instead of guessing. Try a sharper photo with the whole table in the frame, or correct the text by hand before the analysis."),
            ("The app says an allergen was not detected. Is the product safe for me?", "No. Not detected on the label never means allergen-free. The app can only check the text it read. If you have an allergy, always check the packaging yourself."),
            ("Does it work offline?", "Yes. Scanning, analysis, history and comparison all work without the internet. The only exception is the Pro AI summary, which can use Apple Private Cloud Compute when you open it; without a connection it uses the model on your device."),
            ("Is my data sent anywhere?", f'No. Photos, label text and barcodes stay on your device, and there are no accounts, ads or analytics. Details: <a href="privacy.html">Privacy Policy</a>.'),
            ("How do I delete my data?", 'Delete products one by one in the product list, or all of them in Settings → Privacy → "Delete all history". Deleting the app deletes everything. Details: <a href="privacy.html">Privacy Policy</a>.'),
            ("Which devices does it run on?", "iPhone and iPad with iOS 26 or iPadOS 26 or later."),
        ],
    },
    "tr": {
        "title": "How Healthy Destek",
        "description": "How Healthy için destek, iletişim ve sık sorulan sorular.",
        "mark": "Destek", "h1": "How Healthy Destek",
        "meta": "Soru, öneri ya da hata bildirimi için bize yaz.",
        "reply": "Genellikle birkaç gün içinde yanıt verilir.",
        "faq_h": "Sık sorulanlar",
        "faq": [
            ("How Healthy ücretsiz mi?", "Tarama ve tam analiz ücretsiz ve sınırsızdır; Alerjenlerim de öyle. Ücretsiz sürüm 15 ürüne kadar saklar ve 2 ürün karşılaştırır. How Healthy Pro abonelik değil, tek seferlik bir satın almadır: sınırsız geçmiş, 4 ürüne kadar karşılaştırma ve yapay zekâ özeti."),
            ("Satın alımımı nasıl geri yüklerim?", "Uygulamada Ayarlar'ı aç, How Healthy Pro'ya git ve Satın alımları geri yükle'ye dokun (İngilizce arayüzde: Restore Purchases). Satın alırken kullandığın Apple hesabıyla giriş yapmış olmalısın."),
            ("Neden bir değer \"bilinmiyor\" görünüyor?", "Uygulama yalnız etiketten okuyabildiğini gösterir. Bir besin değeri ya da içerik okunamadıysa, fotoğraf bulanıksa ya da eğikse tahmin yürütmez, \"bilinmiyor\" der. Tablonun tamamı kadraja girecek şekilde daha net bir fotoğraf dene ya da analizden önce metni elle düzelt."),
            ("Uygulama alerjenin görülmediğini söylüyor. Ürün benim için güvenli mi?", "Hayır. Etikette görülmeyen bir alerjen, ürünün onu içermediği anlamına gelmez. Uygulama yalnız okuduğu metni kontrol edebilir. Alerjiniz varsa ürün ambalajını her zaman kendiniz kontrol edin."),
            ("İnternetsiz çalışır mı?", "Evet. Tarama, analiz, geçmiş ve karşılaştırma internetsiz çalışır. Tek istisna Pro yapay zekâ özetidir: açtığında Apple Private Cloud Compute'u kullanabilir; bağlantı yoksa cihazındaki model kullanılır."),
            ("Verilerim bir yere gönderiliyor mu?", 'Hayır. Fotoğraflar, etiket metni ve barkodlar cihazında kalır; hesap, reklam ve analitik yoktur. Ayrıntı: <a href="privacy.html">Gizlilik Politikası</a>.'),
            ("Verilerimi nasıl silerim?", 'Ürünleri ürün listesinde tek tek ya da Ayarlar → Gizlilik → "Tüm geçmişi sil" ile hepsini silebilirsin. Uygulamayı silince her şey silinir. Ayrıntı: <a href="privacy.html">Gizlilik Politikası</a>.'),
            ("Hangi cihazlarda çalışır?", "iOS 26 ya da iPadOS 26 veya üzeri iPhone ve iPad."),
        ],
    },
}

PRIVACY = {
    "en": {"mark": "Privacy", "heading": "### 12.3", "description": "What data How Healthy handles, where it is stored and your rights.",
           "updated": "Last updated", "contact": "Contact",
           "re": r"\*\*(.+?)\*\* · Last updated: (.+?) · Contact: (.+)"},
    "tr": {"mark": "Gizlilik", "heading": "### 12.2", "description": "How Healthy'nin hangi verileri işlediği, nerede sakladığı ve haklarınız.",
           "updated": "Son güncelleme", "contact": "İletişim",
           "re": r"\*\*(.+?)\*\* · Son güncelleme: (.+?) · İletişim: (.+)"},
}

PAGES = ["index.html", "support.html", "privacy.html"]
NAV = [("index.html", "home"), ("support.html", "support"), ("privacy.html", "privacy")]

# ---------------------------------------------------------------- ortak parçalar

CHECK = '<svg class="icon" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>'


def esc(s: str) -> str:
    return html.escape(s, quote=False)


def panel(inner: str, cls: str = "") -> str:
    return f'<div class="panel{" " + cls if cls else ""}">{inner}</div>'


def page(lang: str, name: str, title: str, description: str, main: str) -> str:
    ui = UI[lang]
    a = "" if lang == "en" else "../"
    target = "" if name == "index.html" else name
    other_href = ("tr/" if lang == "en" else "../") + target
    nav = []
    for href, key in NAV:
        cur = ' aria-current="page"' if href == name else ""
        link = "./" if href == "index.html" else href
        cls = ' class="home"' if key == "home" else ""
        nav.append(f'        <li{cls}><a href="{link}"{cur}>{esc(ui[key])}</a></li>')
    nav.append(f'        <li><a class="btn surface lang" href="{other_href}" hreflang="{ui["other"]}" lang="{ui["other"]}" title="{ui["other_title"]}">{ui["other_label"]}</a></li>')
    en_abs = BASE + target
    tr_abs = BASE + "tr/" + target
    footer = " · ".join(f'<a href="{h}">{esc(ui[k])}</a>' for h, k in NAV[1:])
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="alternate" hreflang="en" href="{en_abs}">
  <link rel="alternate" hreflang="tr" href="{tr_abs}">
  <link rel="alternate" hreflang="x-default" href="{en_abs}">
  <meta name="theme-color" content="#F5F0E1" media="(prefers-color-scheme: light)">
  <meta name="theme-color" content="#121A15" media="(prefers-color-scheme: dark)">
  <link rel="icon" type="image/png" href="{a}assets/favicon.png">
  <link rel="apple-touch-icon" href="{a}assets/apple-touch-icon.png">
  <link rel="stylesheet" href="{a}assets/style.css?v={CSS_VERSION}">
  <script>document.documentElement.classList.add("js")</script>
  <script src="{a}assets/site.js?v={CSS_VERSION}" defer></script>
</head>
<body{' class="home"' if name == "index.html" else ""}>
  <nav class="nav">
    <div class="wrap">
      <a class="brand" href="./"><img src="{a}assets/logo.png" alt=""><span>How Healthy</span></a>
      <ul>
{chr(10).join(nav)}
      </ul>
    </div>
  </nav>

{main}

  <footer>
    <div class="wrap">
      <span>© {YEAR} Muhammed Ünal</span>
      <span><a href="mailto:{EMAIL}">{EMAIL}</a> · {footer}</span>
    </div>
  </footer>
</body>
</html>
"""


# ---------------------------------------------------------------- sayfalar


def build_index(lang: str) -> str:
    t = INDEX[lang]
    a = "" if lang == "en" else "../"
    steps = "\n".join(
        f'        <li class="rise">{panel(f"<div class=num>{n}</div><h2>{esc(h)}</h2><p>{esc(p)}</p>")}</li>'
        for n, (h, p) in enumerate(t["steps"], 1))
    cards = "\n".join(f'        <div class="rise">{panel(f"<h2>{esc(h)}</h2><p>{esc(p)}</p>")}</div>' for h, p in t["cards"])
    plans = "".join(
        f'<div class="rise">{panel(f"<h2>{esc(h)}</h2><ul class=ticks>" + "".join(f"<li>{CHECK}{esc(x)}</li>" for x in items) + "</ul>", "pro" if i else "")}</div>'
        for i, (h, items) in enumerate(t["plans"]))
    main = f"""  <header class="hero">
    <div>
      <img class="icon" src="{a}assets/logo.png" alt="" width="96" height="96">
      <h1>How Healthy</h1>
      <p class="tagline">{esc(t['tagline'])}</p>
      <div class="controls">
        <span class="btn large" aria-disabled="true">{esc(t['cta'])}</span>
      </div>
    </div>
    <picture class="art">
      <source srcset="{a}assets/brand-logo-dark.png" media="(prefers-color-scheme: dark)">
      <img src="{a}assets/brand-logo.png" alt="" width="466" height="807">
    </picture>
  </header>

  <main class="wrap">
    <section aria-labelledby="how-h">
      <h2 id="how-h" class="table-h">{esc(t['how_h'])}</h2>
      <p class="table-p">{esc(t['how_p'])}</p>
      <ol class="steps">
{steps}
      </ol>
    </section>

    <section class="cards">
{cards}
    </section>

    <section aria-labelledby="plans-h">
      <h2 id="plans-h" class="table-h">{esc(t['plans_h'])}</h2>
      <p class="table-p">{esc(t['plans_note'])}</p>
      <div class="plans">
        {plans}
      </div>
    </section>

    <section class="rise">{panel(f"<h2>{esc(t['honest_h'])}</h2><p>{esc(t['honest_p'])}</p>")}</section>
    <section class="rise">{panel(f"<h2>{esc(t['req_h'])}</h2><p>{esc(t['req_p'])}</p>")}</section>
  </main>"""
    return page(lang, "index.html", t["title"], t["description"], main)


def sheet(mark: str, body: str) -> str:
    return f"""  <main class="wrap page">
    <p class="page-h" aria-hidden="true">{esc(mark)}</p>
    <article class="panel sheet">
{body}
    </article>
  </main>"""


def build_support(lang: str) -> str:
    t = SUPPORT[lang]
    faq = "\n\n".join(f"      <dt>{esc(q)}</dt>\n      <dd>{a}</dd>" for q, a in t["faq"])
    main = sheet(t["mark"], f"""    <h1>{esc(t['h1'])}</h1>
    <p class="meta">{t['meta']}</p>

    <div class="contact">
      <p class="mail"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <p>{esc(t['reply'])}</p>
    </div>

    <h2>{esc(t['faq_h'])}</h2>
    <dl class="faq">
{faq}
    </dl>""")
    return page(lang, "support.html", t["title"], t["description"], main)


def quote_block(text: str, heading: str) -> list[str]:
    lines = text.splitlines()
    start = next(i for i, l in enumerate(lines) if l.startswith(heading))
    block, seen = [], False
    for l in lines[start + 1:]:
        if l.startswith(">"):
            seen = True
            block.append(l[2:] if l.startswith("> ") else "")
        elif seen:
            break
    return block


def inline(text: str) -> str:
    t = esc(text)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(https://[^\s<]+[^\s<.,)])", r'<a href="\1">\1</a>', t)
    t = t.replace(EMAIL, f'<a href="mailto:{EMAIL}">{EMAIL}</a>')
    return t


def build_privacy(lang: str) -> str:
    cfg = PRIVACY[lang]
    quote = quote_block(PRIVACY_SRC.read_text(encoding="utf-8"), cfg["heading"])
    m = re.match(cfg["re"], quote[0])
    title, updated = m.group(1), m.group(2)
    out, para, items = [], [], []

    def flush():
        nonlocal para, items
        if para:
            out.append("<p>" + "<br>".join(inline(p) for p in para) + "</p>")
            para = []
        if items:
            out.append("<ul>\n" + "\n".join(f"  <li>{inline(i)}</li>" for i in items) + "\n</ul>")
            items = []

    def add_text(rest: str):
        # "metin: • madde" biçiminde satır içi liste başlangıcı
        if rest.startswith("• "):
            if para:
                flush()
            items.append(rest[2:])
        elif " • " in rest:
            before, after = rest.split(" • ", 1)
            if items:
                flush()
            para.append(before)
            flush()
            items.append(after)
        elif rest:
            if items:
                flush()
            para.append(rest)

    for raw in quote[1:]:
        if not raw.strip():
            flush()
            continue
        h = re.match(r"\*\*((?:\d+\. )?[^*]+?)\.?\*\*\s*(.*)", raw)
        if h:
            flush()
            out.append(f"<h2>{esc(h.group(1))}</h2>")
            add_text(h.group(2))
            continue
        add_text(raw)
    flush()

    body = "\n    ".join("\n    ".join(b.split("\n")) for b in out)
    main = sheet(cfg["mark"], f"""    <h1>{esc(title)}</h1>
    <p class="meta">{cfg['updated']}: {esc(updated)} · {cfg['contact']}: <a href="mailto:{EMAIL}">{EMAIL}</a></p>
    {body}""")
    return page(lang, "privacy.html", title, cfg["description"], main)


BUILDERS = {"index.html": build_index, "support.html": build_support, "privacy.html": build_privacy}

for lang in ("en", "tr"):
    folder = ROOT if lang == "en" else ROOT / "tr"
    folder.mkdir(exist_ok=True)
    for name in PAGES:
        (folder / name).write_text(BUILDERS[name](lang), encoding="utf-8")
        print(f"{'' if lang == 'en' else 'tr/'}{name}")
