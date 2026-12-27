Keyifli Alıştırmalar
====

[Giriş kitapçığının](../kitapcik/README.md) yanına bir alıştırma defteri.
Kitapçığın her bölümünün her konusu için sıra sıra zorlaşan alıştırmalar;
yanıt anahtarı yok, yanıt yerine o tekniği anlatan ders notuna bağlantı var.

Nasıl çalışılır
--

Her konuda aynı merdiven, dört basamak:

+ **Isınma** &mdash; kitapçıktaki örneği çalıştırıp bir satırını değiştirin.
+ **Alıştırma** &mdash; aynı kalıpla yeni, küçük bir iş.
+ **Zorlayıcı** &mdash; iki kavramı birleştiren ya da bir tuzağı olan soru.
+ **Keşif** &mdash; açık uçlu: Project Euler sorusu ya da küçük bir proje.

Her alıştırmanın `kod/` altında kendi dizini var (`kod/I-3-Z2/` gibi):
başlangıç dosyası `ana.cpp`, girdi gerekiyorsa `girdi`, bir de
`beklenen-cikti`. Çözümünüz doğruysa `make test` &ldquo;Doğru!&rdquo; der;
değilse `diff` farkı gösterir. Keşif alıştırmalarının beklenen çıktısı yok.

```bash
cd alistirma/kod/I-3-Z2
make          # derle ve çalıştır
make test     # beklenen çıktıyla karşılaştır
```

Bölüm III'ten itibaren bir terminal gerekir (kitapçığın kapağındaki *Tezgâhınızı kurun*). Ondan öncesi için tarayıcıda çalışıyorsanız ([OnlineGDB](https://www.onlinegdb.com/online_c++_compiler))
`ana.cpp`'yi yapıştırın, `girdi` dosyasının içeriğini *Input* kutusuna yazın,
çıktıyı gözle karşılaştırın.

Bölümler
--

Çevrimiçi sayfalar bağlantısı olan herkese açık; telefondan da okunur. Aynı
sayfalar GitHub Pages aynasında: [bulent2k2.github.io/cpp_ogreniyoruz/alistirma/](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/00-hazirlik.html).

| | Bölüm | Konu | Alıştırma |
|---|---|---|---|
| Hazırlık | [Tarayıcıda, hiçbir şey yüklemeden](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/00-hazirlik.html) ([kaynak](bolumler/00-hazirlik.html)) | 3 | 12 |
| I | [İlk Adımlar](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/01-ilk-adimlar.html) ([kaynak](bolumler/01-ilk-adimlar.html)) | 6 | 29 |
| II | [Veriyi Düzenlemek](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/02-veri.html) ([kaynak](bolumler/02-veri.html)) | 8 | 37 |
| III | [Programcının Zanaatı](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/03-zanaat.html) ([kaynak](bolumler/03-zanaat.html)) | 7 | 27 |
| IV | [Özyineleme ve Arama](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/04-ozyineleme.html) ([kaynak](bolumler/04-ozyineleme.html)) | 7 | 32 |
| V | [Çizgeler ve Gezintiler](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/05-cizgeler.html) ([kaynak](bolumler/05-cizgeler.html)) | 10 | 42 |
| VI | [Dinamik Programlama](https://bulent2k2.github.io/cpp_ogreniyoruz/alistirma/06-dp.html) ([kaynak](bolumler/06-dp.html)) | 7 | 30 |

Bölüm metinleri `bolumler/*.html` dosyalarında, kitapçıkla aynı düzende;
`make html` ile `cikti/` altında yayımlanabilir sayfalar üretilir. Biçem
kardeş kitapçıktan (`../kitapcik/ortak.css`) gelir, `ek.css` yalnızca vurgu
rengini ve basamak rozetlerini ekler.

Basılı ve e-kitap
--

Defterin tamamı tek dosyada da duruyor; tıklayınca iner:

+ [PDF](https://raw.githubusercontent.com/bulent2k2/cpp_ogreniyoruz/main/kitap/Keyifli-Alistirmalar-Cpp.pdf) &mdash; A4'e basılmak üzere
  düzenlendi. Kâğıtta tıklanacak bir şey olmadığı için üç kademeli ipuçları
  (Düşünce / Yaklaşım / İlk satır) açık basılır: takılmadan okumayın, bir
  kâğıtla örtün. Çevrimiçi sayfada ipuçları kapalı gelir, tıklayınca açılır.
+ [EPUB](https://raw.githubusercontent.com/bulent2k2/cpp_ogreniyoruz/main/kitap/Keyifli-Alistirmalar-Cpp.epub) &mdash; telefon, tablet ve
  e-kitap okuyucular için; ipuçları orada da açık kutular.

Kitapçıktaki gibi yeniden üretmek için `make pdf epub` (araçlar için
[`../kitapcik/yapim.md`](../kitapcik/yapim.md)); kapak resmi `make kapak`.

Yazarken dikkat edilenler
--

+ **Çözüm yok, çıktı var.** Depoda hiçbir alıştırmanın çözümü yok;
  `beklenen-cikti` dosyaları çalıştırılmış gerçek çıktılardır.
+ **Kasıtlı hatalar kasıtlıdır.** Hazırlık'taki &ldquo;Hata iletisini
  okumak&rdquo; dizinlerinin bir kısmı bilerek derlenmez; `make -C kod derle`
  onları &ldquo;derlenmedi&rdquo; diye listeler, sorun değil.
+ **Öğrenci adı yok.** Kitapçıktaki gibi &ldquo;bir arkadaşınız&rdquo;,
  &ldquo;takımınız&rdquo;.

Lisans
--

Metin [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.tr),
kod MIT; ayrıntısı kök dizindeki [LICENSE](../LICENSE) dosyasında.
