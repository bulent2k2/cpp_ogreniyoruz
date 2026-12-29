#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Koco kitapçığını yapan betik. (kitapcik/yap.py'nin kardeşi.)

Girdi : ../kitapcik/ortak.css + ek.css + bolumler/*.html (gövde parçaları)
Çıktı : cikti/<dosya>.html       -> her biri tek başına yayımlanabilir (artifact)
        cikti/kitapcik-tam.html  -> hepsi bir arada, PDF için

Kullanım:  python3 kitapcik-koco/yap.py
"""

import base64
import html
import mimetypes
import os
import pathlib
import re
import sys

KOK = pathlib.Path(__file__).resolve().parent
# Biçemin tamamı kardeş kitapçıktan geliyor; ek.css yalnızca vurgu rengini
# değiştiriyor ki iki kitapçık ilk bakışta ayırt edilsin.
ORTAK = ((KOK.parent / "kitapcik" / "ortak.css").read_text(encoding="utf-8")
         + "\n" + (KOK / "ek.css").read_text(encoding="utf-8"))
CIKTI = KOK / "cikti"
CIKTI.mkdir(exist_ok=True)
# yazı tipleri de kardeş kitapçıktan (bkz. kitapcik/yazitipi/indir.py)
YAZITIPI = KOK.parent / "kitapcik" / "yazitipi" / "yazitipi.css"
# kod bloklarındaki "Hepsini seç" düğmesinin betiği
KOPYALA = KOK.parent / "kitapcik" / "kopyala.js"

# Bölüm metinlerindeki resim yolları cikti/ dizinine göre yazılıyor
# (../../kitapcik/resim/<ad>, ../../kitap/kapak-koco.png). Tek başına
# yayımlanan sayfalarda resimler data URI olarak gömülüyor.
RESIM_DESENI = re.compile(r'src="((?:\.\./)+[^"]+)"')

BASLIK = "Programlamaya ve Algoritmalara Keyifli ve İşlevsel Bir Giriş"

FONT = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?'
    "family=Bitter:ital,wght@0,400;0,600;0,700;1,400&"
    "family=IBM+Plex+Mono:ital,wght@0,400;0,500;0,600;1,400&"
    "family=IBM+Plex+Sans:ital,wght@0,400;0,500;0,600;1,400&"
    'display=swap">'
)

# (dosya, kısa ad, artifact başlığı, tek satırlık tanıtım)
BOLUMLER = [
    ("00-kapak",      "Kılavuz",               "Keyifli ve İşlevsel Bir Giriş",
     "Koco ile programlamaya ve algoritmalara giriş kitapçığının kapağı, çalışma yöntemi ve içindekiler."),
    ("01-ilk-adimlar", "I. İlk Adımlar",       "Kaplumbağayla İlk Adımlar",
     "Kaplumbağa komutları, değerler, türler ve işlevler: ilk çizimleriniz ve ilk oyununuz."),
    ("02-veri",       "II. Veriyi Düzenlemek", "Veriyi Düzenlemek",
     "Dizinler, kümeler, eşlemler ve üç sihirli işlem: işle, ele, indirge."),
    ("03-soyutlama",  "III. Soyutlama",        "Soyutlama Sanatı",
     "İşlevleri girdi yapan işlevler, değişmez değerler, sınama ve ölçme."),
    ("04-ozyineleme", "IV. Özyineleme",        "Özyineleme ve Fraktallar",
     "Kendini çağıran işlevler ve gözle görülür özyineleme: ağaçlar, Koch tanesi, Hanoi."),
    ("05-cizgeler",   "V. Çizgeler",           "Çizgeler ve Gezintiler",
     "Derinlemesine ve enlemesine gezi, bu sefer işlevsel: değişmez kümelerle çizge gezmek."),
    ("06-dp",         "VI. Dinamik Programlama", "Dinamik Programlama",
     "Bellekle hızlandırma, ızgara yolları, bozuk paralar; Mandelbrot ve yola devam."),
    ("07-sozluk",     "Sözlük",                "Küçük Sözlük",
     "Kitapçıktaki terimlerin Türkçesi, Scala'daki ve İngilizcedeki karşılığı, bir cümlelik anlamı."),
]

SIRA = [b[0] for b in BOLUMLER]
AD = {b[0]: b[1] for b in BOLUMLER}
BAS = {b[0]: b[2] for b in BOLUMLER}

# Başlıklara kimlik (id): "Her türün bir sınırı var" -> her-turun-bir-siniri-var.
# Alıştırma defteri ve kavram dizini bölüm sayfasına değil, doğrudan altbölüme
# bağlanabilsin; PDF'te de yer imi olsun. Aynı dönüşümü defterin üreteci de
# kullanıyor; değiştirirseniz orayı da değiştirin.
TURKCE = str.maketrans("çğıöşüâîûÇĞİÖŞÜÂÎÛ", "cgiosuaiuCGIOSUAIU")


def kimlik(metin: str) -> str:
    metin = re.sub(r'<span class="yol[^"]*">.*?</span>', "", metin, flags=re.S)  # okuma yolu imi kimliğe girmesin
    t = html.unescape(re.sub(r"<[^>]+>", "", metin)).translate(TURKCE).lower()
    return re.sub(r"[^a-z0-9]+", "-", t).strip("-") or "altbolum"


def kimlik_ver(govde_html: str) -> str:
    gorulen: set[str] = set()

    def yap(m):
        etiket, nitelik, icerik = m.group(1), m.group(2), m.group(3)
        if " id=" in nitelik:
            return m.group(0)
        k = kimlik(icerik)
        n, i = k, 2
        while n in gorulen:
            n, i = f"{k}-{i}", i + 1
        gorulen.add(n)
        return f'<{etiket} id="{n}"{nitelik}>{icerik}</{etiket}>'

    return re.sub(r"<(h[23])([^>]*)>(.*?)</\1>", yap, govde_html, flags=re.S)


def govde(slug: str) -> str:
    yol = KOK / "bolumler" / f"{slug}.html"
    if not yol.exists():          # henüz yazılmamış bölüm: yapıyı bozmasın
        return f'<header class="ust"><h1>{BAS[slug]}</h1></header>'
    return kimlik_ver(yol.read_text(encoding="utf-8").strip())


def gezinme(slug: str, baglantilar: dict[str, str] | None) -> str:
    """Alt gezinme çubuğu. baglantilar verilmezse (PDF) hiç basılmaz."""
    if baglantilar is None:
        return ""
    i = SIRA.index(slug)
    onceki = SIRA[i - 1] if i > 0 else None
    sonraki = SIRA[i + 1] if i < len(SIRA) - 1 else None
    sol = sag = ""
    if onceki and baglantilar.get(onceki):
        sol = (f'<a href="{baglantilar[onceki]}"><span class="yon">Önceki</span>'
               f"{AD[onceki]}</a>")
    if sonraki and baglantilar.get(sonraki):
        sag = (f'<a class="sag" href="{baglantilar[sonraki]}"><span class="yon">Sonraki</span>'
               f"{AD[sonraki]}</a>")
    if not sol and not sag:
        return ""
    return f'<nav class="gezinme">{sol or "<span></span>"}{sag}</nav>'


def icerik_seridi(slug: str, baglantilar: dict[str, str] | None) -> str:
    """Başlıktaki bölüm şeridi. Bağlantı yoksa düz yazı olarak basılır."""
    ogeler = []
    for s in SIRA:
        if s == "00-kapak" and slug == "00-kapak":
            continue   # kapak sayfası kendi kendine bağlantı vermesin
        etiket = AD[s]
        if s == slug:
            ogeler.append(
                f'<li><a aria-current="page" style="border-color:var(--mavi);'
                f'color:var(--mavi)">{etiket}</a></li>'
            )
        elif baglantilar and baglantilar.get(s):
            ogeler.append(f'<li><a href="{baglantilar[s]}">{etiket}</a></li>')
        else:
            ogeler.append(f"<li><a>{etiket}</a></li>")
    return '<ul class="icerik-seridi">' + "".join(ogeler) + "</ul>"


def kur(slug: str, baglantilar: dict[str, str] | None, tam: bool = False) -> str:
    g = govde(slug)
    g = g.replace("<!--ICERIK-SERIDI-->", icerik_seridi(slug, baglantilar))
    g = g.replace("<!--GEZINME-->", gezinme(slug, baglantilar))
    # PDF'te tüm bölümler tek belgede: iç bağlantıları çapa yap
    if tam:
        for s in SIRA:
            g = g.replace(f'href="{{{{{s}}}}}"', f'href="#{s}"')
    else:
        for s in SIRA:
            hedef = (baglantilar or {}).get(s)
            g = re.sub(
                r'href="\{\{' + re.escape(s) + r'\}\}"',
                f'href="{hedef}"' if hedef else 'href="#"',
                g,
            )
    return g


def resimleri_goem(metin: str) -> str:
    """Resimleri data URI olarak gömer: sayfa tek başına taşınabilsin diye."""
    def degistir(eslesme):
        ad = eslesme.group(1)
        yol = (CIKTI / ad).resolve()
        if not yol.exists():
            return eslesme.group(0)
        tur = mimetypes.guess_type(ad)[0] or "image/jpeg"
        veri = base64.b64encode(yol.read_bytes()).decode("ascii")
        return f'src="data:{tur};base64,{veri}"'
    return RESIM_DESENI.sub(degistir, metin)


# Yayımlanan sayfanın arama açıklaması: sayfa ne, içinde ne yapılır, nasıl görünür.
# Yayım aracı her sayfada <title>'dan hemen sonra bu etiketi istiyor (en çok 600 harf).
ARAMA_TURU = "kitapçığı"
ARAMA_SONU = ("Kareli defter zeminli uzun bir okuma sayfası; kod blokları koyu terminal kartları gibi görünür, kaplumbağa çizimleri ve alıştırmalar içerir. Ders notu ya da eğitim kitabı gibi okunur.")


def arama_etiketi(kisa: str, tanit: str) -> str:
    metin = f"{BASLIK} {ARAMA_TURU}, {kisa}. {tanit} {ARAMA_SONU}"
    assert len(metin) < 600, f"arama açıklaması çok uzun: {kisa}"
    return f'<meta name="claude:search" content="{html.escape(metin, quote=True)}">'


def artifact_yaz(baglantilar: dict[str, str]) -> None:
    """Her bölüm için tek başına yayımlanabilir dosya."""
    for slug, kisa, baslik, tanit in BOLUMLER:
        icerik = resimleri_goem(kur(slug, baglantilar, tam=False))
        html = (
            f"<title>{baslik}</title>\n{arama_etiketi(kisa, tanit)}\n{FONT}\n"
            f"<style>\n{ORTAK}\n</style>\n"
            # Tek başına yayımlanan sayfada <html lang> bizden çıkmıyor;
            # Türkçe büyük harf (i -> İ) doğru olsun diye burada kuruyoruz.
            '<script>document.documentElement.lang = "tr"</script>\n'
            f'<div class="sayfa">\n{icerik}\n</div>\n'
            f"{kopyala_betigi()}"
        )
        (CIKTI / f"{slug}.html").write_text(html, encoding="utf-8")


def kopyala_betigi() -> str:
    """Kod bloklarına "Hepsini seç" düğmesini ekleyen betik, sayfanın içine
    gömülü. Tek başına yayımlanan sayfanın yanında ayrı dosya bulunmadığı için
    gömmek gerekiyor; EPUB'da ise paketin içine dosya olarak konuyor."""
    if not KOPYALA.exists():
        return ""
    return "<script>\n" + KOPYALA.read_text(encoding="utf-8") + "</script>\n"


def yerel_yazitipi() -> str:
    """PDF için yazı tipleri yerelden gelsin: ağ yoksa ya da Google Fonts
    yüklenemezse Chromium sessizce sistem yazı tipine düşüyor ve PDF başka
    görünüyordu. Yayımlanan sayfalar (artifact) Google Fonts'u kullanmaya
    devam ediyor; oralarda yerel dosya yok."""
    if not YAZITIPI.exists():
        return FONT
    css = YAZITIPI.read_text(encoding="utf-8")
    yol = os.path.relpath(YAZITIPI.parent, CIKTI).replace(os.sep, "/")
    return "<style>\n" + css.replace("url('", f"url('{yol}/") + "</style>"


def tam_yaz() -> None:
    """Hepsi bir arada: PDF için tam belge."""
    parcalar = [
        '<section class="pdf-kapak">'
        f'<img src="../../kitap/kapak-koco.png" alt="{BASLIK}">'
        "</section>"
    ]
    for i, slug in enumerate(SIRA):
        sinif = "bolum-basi" if i > 0 else ""
        parcalar.append(
            f'<section id="{slug}" class="{sinif}">\n{kur(slug, None, tam=True)}\n</section>'
        )
    html = (
        "<!doctype html>\n"
        '<html lang="tr" data-theme="light">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{BASLIK}</title>\n{yerel_yazitipi()}\n"
        f"<style>\n{ORTAK}\n</style>\n</head>\n<body>\n"
        f'<div class="sayfa">\n' + "\n".join(parcalar) + "\n</div>\n"
        + kopyala_betigi() + "</body>\n</html>\n"
    )
    # PDF kâğıtta yaşar: kardeş kitapçık, defter, dizin ve Kitaplık bağlantıları
    # kalıcı Pages adresine gitsin (bkz. kitaplik/adresler.py).
    sys.path.insert(0, str(KOK.parent / "kitaplik"))
    import adresler
    html = adresler.cevir(html)
    (CIKTI / "kitapcik-tam.html").write_text(html, encoding="utf-8")


if __name__ == "__main__":
    baglanti_dosyasi = KOK / "baglantilar.txt"
    baglantilar = {}
    if baglanti_dosyasi.exists():
        for satir in baglanti_dosyasi.read_text(encoding="utf-8").splitlines():
            satir = satir.strip()
            if not satir or satir.startswith("#") or " " not in satir:
                continue
            k, v = satir.split()[:2]   # ilk adres: claude.ai sayfası
            baglantilar[k] = v
    artifact_yaz(baglantilar)
    tam_yaz()
    print(f"{len(BOLUMLER)} bölüm + tam belge yazıldı -> {CIKTI}")
