Kitapçığın yapımı
==================

Kitapçığı yeniden üretmek, bölüm eklemek ya da betiklerini kurcalamak
isteyenler için: kaynak dosyaların düzeni, gerekli araçlar, yapım adımları
ve iki küçük yardımcı. Kitapçığın kendisi ve okuma bağlantıları
[README](README.md) dosyasında.


Resimler
--

`resim/` dizinindeki görseller kitapçığın son bölümünde, &ldquo;Yola devam&rdquo;
başlığı altında kullanılıyor: Koch tanesi (özyineleme), Mandelbrot kümesi
(karmaşık sayılar), çokgen çerçeve ve üç cisim probleminin üç ayrı
çalıştırması. Hepsi Koco ortamında yazılmış programların çıktısı.

Bölüm metinlerinde `../resim/<ad>` diye anılıyorlar. Bu yol PDF için
doğrudan çalışıyor; `yap.py` tek başına yayımlanan sayfalarda onları data
URI olarak gömüyor, `epub.py` de EPUB paketinin içine `resim/` altına
kopyalayıp bildirime ekliyor.

Kapaktaki kolaj ise `ileri/dersler/resim/` dizinindeki, derste elle çizilmiş
çizge şekillerinden oluşuyor. Aynı kapak üç yerde birden görünüyor: PDF'in ilk
sayfası, EPUB'ın kapağı ve çevrimiçi kapak sayfasının başındaki görsel. Bu
sonuncusu yalnızca ekran içindir; baskıda ve EPUB'da gizlenir, çünkü oralarda
kapak zaten var.

Örnek programlar
--

`kod/` dizinindeki **25 programın hepsi derlenip çalıştırıldı**; kitapçıktaki
çıktılar gerçek çıktılardır. Hepsini bir kerede sınamak için:

```bash
cd kitapcik/kod
make          # hepsini derle
make calistir # girdi istemeyenleri çalıştır
make temizle
```

`kod/asal-projesi/` ise kitapçığın üçüncü bölümünde anlatılan çok dosyalı
proje düzeninin çalışan hâli: `Makefile` + başlık dosyası + `assert`
denemeleri + altın dosya testi.

```bash
cd kitapcik/kod/asal-projesi
make        # derle ve çalıştır
make test   # altın dosyayla karşılaştır
make temizle
```


Gerekli araçlar
--

Kitapçığı yeniden üretmek için üç araç gerekiyor: **Python 3.10+**
(`yap.py`, `epub.py`), **Node.js 18+** ve **Playwright + Chromium**
(`pdf.mjs`, `kapak.mjs`). Playwright'ı depo kökünde bir kere kurmak
yeterli; betikler onu önce yerel `node_modules`'tan, bulamazsa bilinen
konumlardan arar.

Yazı tipleri (Bitter, IBM Plex Sans, IBM Plex Mono) `yazitipi/` dizininde,
depoda duruyor; PDF ve kapak onları yerelden okur, ağ bağlantısı gerekmez ve
çıktı her makinede aynı olur. (Eskiden Google Fonts'tan yükleniyordu; ağ
yoksa Chromium sessizce sistem yazı tipine düşüyor, PDF başka görünüyordu.)
Çevrimiçi yayımlanan sayfalar Google Fonts'u kullanmaya devam eder. Yazı
tiplerini yenilemek gerekirse `python3 kitapcik/yazitipi/indir.py`.

**macOS** ([Homebrew](https://brew.sh) ile):

```bash
brew install python3 node
cd <depo-kökü>
npm install playwright
npx playwright install chromium
```

**Windows** (PowerShell; `winget` yerine [python.org](https://python.org) ve
[nodejs.org](https://nodejs.org) kurucuları da olur):

```powershell
winget install Python.Python.3.12 OpenJS.NodeJS.LTS
cd <depo-kökü>
npm install playwright
npx playwright install chromium
```

**Linux** (Debian/Ubuntu):

```bash
sudo apt install python3 nodejs npm
cd <depo-kökü>
npm install playwright
npx playwright install chromium
npx playwright install-deps chromium   # tarayıcının sistem bağımlılıkları
```

EPUB doğrulaması için (isteğe bağlı): `pip install epubcheck`.
`npm install`'ın depo köküne bıraktığı `node_modules/`, `package.json` ve
`package-lock.json` sürüm denetiminin dışındadır (`.gitignore`).

Kitapçığı yeniden yapmak
--

Bölümlerin metni `bolumler/*.html` dosyalarında (yalnızca gövde), ortak biçem
`ortak.css` içinde. `yap.py` ikisini birleştirip iki çıktı üretiyor:

+ `cikti/<bölüm>.html` &mdash; her biri tek başına yayımlanabilir sayfa
+ `cikti/kitapcik-tam.html` &mdash; hepsi bir arada, PDF için

```bash
cd kitapcik
make            # html + pdf + epub
make html       # yalnızca cikti/*.html
make pdf        # yalnızca PDF
make epub       # yalnızca EPUB
make denetle    # epubcheck ile doğrula
```

Betikleri tek tek de çağırabilirsiniz:

```bash
python3 kitapcik/yap.py     # html'leri üret
node kitapcik/pdf.mjs       # PDF'i üret  (kitap/ dizinine yazar)
python3 kitapcik/epub.py    # EPUB'ı üret (kitap/ dizinine yazar)
```

EPUB için ayrı bir biçem dosyası var (`epub.css`): e-kitap okuyucularda
akışkan olsun diye ızgara düzeni ve kareli defter zemini yok, kod blokları
da açık zeminli. Kapak resmi (`kitap/kapak.png`) `kapak-tasarim.html` sayfasının ekran
görüntüsü; yeniden üretmek için `node kitapcik/kapak.mjs`. Kapaktaki kolaj
`ileri/dersler/resim/` dizinindeki, derste elle çizilmiş çizge şekillerinden
oluşuyor. Aynı kapak PDF'in de ilk sayfası.

Üretilen EPUB, `epubcheck` doğrulamasını hatasız ve uyarısız geçiyor:

```bash
pip install epubcheck
python3 -m epubcheck kitap/Programlamaya-ve-Algoritmalara-Keyifli-Bir-Baslangic.epub
```

`baglantilar.txt` yayımlanan bölümlerin adreslerini tutuyor, iki sütun hâlinde:
claude.ai sayfası ve GitHub Pages aynası. `yap.py` ilk adresi bölümler arası
bağlantılara yerleştiriyor. Bölüm eklerseniz `yap.py` içindeki `BOLUMLER`
listesine de eklemeyi unutmayın.

Kod bloklarındaki &ldquo;Hepsini seç&rdquo; düğmesi
--

Kod bloklarının sağ üst köşesinde bir düğme var: tıklayınca bloğun tamamını
seçip panoya kopyalıyor, örneği çevrimiçi bir derleyiciye yapıştırmak kolay
olsun diye. Kodu `kopyala.js` içinde; `yap.py` sayfaların içine gömüyor,
`epub.py` de EPUB paketine dosya olarak koyuyor.

Yapıştırılacak bir betik olmayan bloklar düğme almıyor: program çıktısı,
uçbirim dökümü, derleyici hatası, izleme, tümevarım formülü. Bunlar
`<figure class="kod kopyalanmaz">` diye işaretli &mdash; **yeni bir çıktı bloğu
yazarken sınıfı koymayı unutmayın.** Eskiden başlıktaki ada (`çıktı`)
bakılıyordu; adlar çeşitlenince (`terminal`, `izleme`, `çalışırken`,
`tümevarım`, `derleyici` ...) eleme sessizce eskiyordu.

Düğme HTML'e yazılmıyor, betik ekliyor. Böylece betiğin çalışmadığı yerde ölü
bir düğme görünmüyor: baskıda `ortak.css` zaten gizliyor, betik çalıştırmayan
e-kitap okuyucularında ise düğme hiç oluşmuyor. Kâğıtta panosu olmadığı için
PDF'te düğme yok. Aynı düğme Koco kitapçığında da var; betik ikisi için ortak.

Çevrimiçi sayfayı yayımlarken
--

`cikti/<bölüm>.html` bir sayfa parçasıdır: `<title>` ile başlar, `<html>` ve
`<body>` sarmalayıcısı yoktur. İki şeye dikkat:

+ **Arama açıklaması.** Yayım aracı her sayfada `<title>`'dan hemen sonra
  `<meta name="claude:search" ...>` etiketi istiyor: sayfa ne, içinde ne
  yapılır, nasıl görünür; en çok 600 harf. Dört `yap.py` bunu kendisi yazar
  (`arama_etiketi()`): eserin adı, bölümün kısa adı ve `BOLUMLER`'deki tek
  satırlık tanıtım, ardından eserin ortak cümlesi (`ARAMA_SONU`). Bölümün
  tanıtımını değiştirirseniz açıklama da değişir. Kitaplık'ın üç sayfasında
  etiket kaynağın ikinci satırında elle yazılıdır.
+ **Sarmalayıcı.** Eski yayım aracı parçayı kendisi sarıyordu; yenisi tam bir
  belge bekliyor. Yayımlarken parçanın başına
  `<!doctype html><html><head>...</head><body>`, sonuna `</body></html>`
  eklenir; canlı sayfanın ilk satırı örnektir. Kaynak ve `cikti/` parça olarak
  kalır, `geri_al.py` de gövdeyi `<div class="sayfa">`'dan aldığı için
  sarmalayıcıdan etkilenmez.

GitHub Pages aynası (`docs/`) bu etiketleri taşımaz; `kitaplik/yap.py`
`claude:` ile başlayan etiketleri ayıklar.

Çevrimiçi sayfa ile kaynak ayrışırsa
--

Bir bölüm çevrimiçi sayfada düzeltilip yeniden yayımlanır ama kaynak dosya
depoya işlenmezse PDF ile EPUB geride kalır (bir kere oldu). `geri_al.py`
yayımlanan sayfayı alıp `yap.py`'nin dönüşümlerini tersine çevirir ve kaynakla
karşılaştırır; resimleri bayt bayt denetler:

```bash
# sayfayı tarayıcıdan kaydedin (ya da artifact'in ham HTML'ini alın), sonra:
python3 kitapcik/geri_al.py kitapcik 02-veri ~/indirilen/sayfa.html         # farkı göster
python3 kitapcik/geri_al.py kitapcik 02-veri ~/indirilen/sayfa.html --yaz   # kaynağı sayfaya eşitle
```

Çıkış kodu 0 ise aynı, 1 ise farklı. Aynı betik Koco kitapçığı için de
çalışır: ilk bağımsız değişkeni `kitapcik-koco` yapın.

GitHub Pages aynası
--

Çevrimiçi bölümler claude.ai sayfalarında; bir de GitHub Pages aynası var:
[bulent2k2.github.io/cpp_ogreniyoruz](https://bulent2k2.github.io/cpp_ogreniyoruz/). İki adres aynı içeriği taşır; biri
açılmazsa öteki. Aynayı `kitaplik/ayna.py` üretir, çıktı depo kökündeki `docs/`
dizinine gider ve depoya işlenir; Pages o dizinden sunar (depo ayarları →
Pages → `main` dalı, `/docs`).

```bash
make -C kitaplik ayna     # python3 kitaplik/ayna.py -> docs/
```

Betik dört eserin (`kitapcik`, `kitapcik-koco`, `alistirma`, `alistirma-koco`)
kendi `yap.py`'sini yükleyip `kur()` ile bölüm gövdesini kurar, tam HTML'e
sarar ve iki dönüşüm uygular:

+ Bölümler arası bağlantılar claude.ai adresleri yerine göreli yollara gider:
  `baglantilar.txt`'deki ilk adres `docs/` içindeki dosyaya çevrilir, `#çapa`
  olduğu gibi kalır. Böylece ayna kendi içinde kapalıdır.
+ Resimler gömülmez (sayfa şişmesin) ve `docs/`'a kopyalanmaz (ikili dosya
  çoğalmasın); deponun ham GitHub adresinden (`raw.githubusercontent.com`)
  okunur. Yazı tipleri yayımlanan sayfalardaki gibi Google Fonts'tan gelir.

PDF ve EPUB de kendi başlarına yaşar: kardeş kitapçığa, deftere, dizine ve
Kitaplık'a giden bağlantılar orada da claude.ai yerine kalıcı Pages adresine
çevrilir. Çeviriyi `kitaplik/adresler.py` yapar; `yap.py` (PDF'in birleşik
belgesi) ve `epub.py` onu çağırır. Adreslerin kaynağı yine `baglantilar.txt`'nin
üçüncü sütunudur.

Kitaplık sayfaları (`kitaplik.html` → `docs/index.html`, `dizin.html`,
`inceleme.html`, `dizin-veri.js`) de aynı adres çevirisinden geçer. Betik
bitince aynadaki göreli bağlantıları ve çapaları denetler; kırık varsa adını
basar ve 1 ile çıkar.

Bölüm metnini, Kitaplık sayfalarını ya da `baglantilar.txt`'yi değiştirdiyseniz
`make -C kitaplik ayna` deyip `docs/`'u da commit edin; yoksa ayna geride kalır.
`docs/` içindeki dosyaları elle düzenlemeyin.

Alıştırma defterlerinin PDF ve EPUB'ı
--

İki defterin (`alistirma/`, `alistirma-koco/`) de kendi `pdf.mjs`, `epub.py` ve
kapak betiği var; kitapçıklarınkinin kardeşleri, araçlar aynı (Python 3.10+,
Node + Playwright, isteğe bağlı `epubcheck`). Çıktılar `kitap/` dizinine gider:

```bash
make -C alistirma pdf epub        # kitap/Keyifli-Alistirmalar-Cpp.pdf / .epub
make -C alistirma-koco pdf epub   # kitap/Keyifli-Alistirmalar-Koco.pdf / .epub
make -C alistirma kapak           # kitap/kapak-alistirma.png (Koco: kapak-alistirma-koco.png)
```

Kitapçıklardan üç fark var:

+ **İpuçları.** Ekranda üç kademeli ipuçları kapalı `<details>` kutularıdır;
  kâğıtta ve çoğu e-kitap okuyucuda açılamazlar. `pdf.mjs` basmadan önce hepsini
  açar, `epub.py` düz kutulara çevirir. Başlıklarının yanındaki aç/kapa imi
  baskıda gizlenir (`alistirma/ek.css`, baskı bloğu).
+ **Biçem.** EPUB biçemi kitapçığın `kitapcik/epub.css` dosyasına
  `alistirma/epub-ek.css` eklenerek kurulur (basamak rozetleri, ipucu kutuları,
  Koco cildinin "Tuvalde" tarifi). Ekran biçemindeki CSS değişkenleri EPUB'da yok;
  renkler orada düz yazılı.
+ **Kapak.** Kitapçıklarınki gibi `kapak-tasarim.html` ekran görüntüsü; ama
  resim yok, dört basamağın dört kartı var.

Bölüm kaynaklarında `<` ve `&` kaçışlı olmalı (`&lt;`, `&amp;`): tarayıcı
kaçışsız olanı hoş görür, EPUB'ın XHTML'i görmez ve `epub.py` bunu satırıyla
söyleyerek durur. Bağlantıları Pages adresine çevirmek `kitaplik/adresler.py`'nin
işi (yukarıdaki bölüm).

