# BLM101 Dönem Projesi: PPM Formatında Görsel Üretici

## Öğrenci Bilgileri

| Alan | Bilgi |
|---|---|
| Ad Soyad | Ersin Polat |
| Öğrenci Numarası | 23360859701 |
| Ders | BLM101 - Bilgisayar Mühendisliğine Giriş |
| Üniversite | Bursa Teknik Üniversitesi - Bilgisayar Mühendisliği |

## Proje Konusu

Öğrenci numarasının son rakamı **1** olduğu için atanan konu **2. Proje: Görsel Veri Temsili ve Piksel Sanatı**dır. Uygulamanın adı **Python ile PPM Formatında Görsel Üretici (Pixel Art Generator)**dır.

Kitap referansı: Chapter 1, Section 1.4 - Representing Information: Images and Color.

## Projenin Amacı

Bu proje, Python ile piksel tabanlı görseller üretir ve bunları metin tabanlı PPM (P3) dosyası olarak kaydeder. Kullanıcı desen türünü, görsel boyutunu ve renkleri belirler.

## Repo İçeriği

```text
BLM101_23360859701_ErsinPolat/
├── README.md
├── sunum.pdf
├── src/
│   └── ppm_generator.py
├── tests/
│   └── test_ppm_generator.py
└── ornek_ciktilar/
    ├── satranc.ppm
    ├── satranc_onizleme.png
    ├── bayrak.ppm
    ├── bayrak_onizleme.png
    ├── gradyan.ppm
    └── gradyan_onizleme.png
```

## Özellikler

1. **Satranç tahtası deseni:** İki rengin kare hücrelerde dönüşümlü kullanılması.
2. **Renkli şeritler:** 2-10 renk arasında yatay veya dikey şeritler oluşturulması.
3. **Gradyan:** İki RGB rengi arasında yatay veya dikey doğrusal geçiş.
4. Genişlik ve yükseklik kullanıcı tarafından 1-500 piksel aralığında seçilir.
5. Her RGB kanalı 0-255 aralığında doğrulanır.
6. Üretilen dosyalar proje içindeki `ornek_ciktilar/` klasörüne kaydedilir.

## Gereksinimler

- Python 3.8 veya üzeri önerilir.
- Harici Python paketi gerekmez; yalnızca standart kütüphaneler kullanılır.

## Kurulum ve Çalıştırma

Terminali proje ana klasöründe açın. Komutu **proje ana klasöründeyken** çalıştırın:

```bash
python3 src/ppm_generator.py
```

Menüden `1`, `2` veya `3` seçin. Ardından görsel boyutunu ve istenen RGB renklerini girin. Program dosya adını sorar ve `.ppm` dosyasını `ornek_ciktilar/` klasörüne kaydeder. `0` seçeneği programdan çıkar.

### RGB girişi örneği

Renk şu biçimde girilir: `255,0,0`. Bu değer kırmızıyı temsil eder. Her bileşen 0-255 arasında bir tam sayı olmalıdır.

## PPM (P3) Dosya Yapısı

PPM (Portable Pixmap), raster görüntüleri saklamak için kullanılan basit bir formattır. Bu projede metin tabanlı P3 çeşidi kullanılır. Örnek:

```text
P3
4 2
255
255 0 0   0 255 0   0 0 255   255 255 255
0 0 0     50 50 50  150 150 150  200 200 200
```

- İlk satır `P3`: metin tabanlı PPM biçimini belirtir.
- İkinci satır: genişlik ve yükseklik.
- Üçüncü satır: en büyük renk kanalı değeri; projede `255`.
- Devamındaki değerler: piksellerin R, G ve B bileşenleri. Veriler soldan sağa ve yukarıdan aşağıya yazılır.

## Algoritma ve Veri Yapısı

Görüntü, iki boyutlu bir Python listesi olarak tutulur: `pikseller[satir][sutun] = (R, G, B)`. Dış `for` döngüsü satırları (`y`), iç `for` döngüsü sütunları (`x`) gezer. Her koordinat için desen fonksiyonu bir RGB üçlüsü belirler. Son olarak `ppm_yaz()` başlık ve piksel verilerini dosyaya yazar.

### Satranç deseni

Kare boyutu `k` olmak üzere renk seçimi:

```python
(x // k + y // k) % 2
```

Sonuç çiftse birinci, tekse ikinci renk kullanılır.

### Şeritli desen

Yatay şeritlerde renk indeksi `y * serit_sayisi // yukseklik`, dikey şeritlerde `x * serit_sayisi // genislik` formülüyle hesaplanır. Böylece görsel eşit bantlara bölünür.

### Gradyan

Geçiş yönündeki konum oranı `t`, 0 ile 1 arasında hesaplanır. Her renk kanalı için:

```text
deger = baslangic + (bitis - baslangic) * t
```

Sonuç `round()` ile tam sayıya yuvarlanır. Genişlik veya yükseklik 1 olduğunda sıfıra bölme oluşmaması için `t = 0` alınır.

## Fonksiyonların Görevleri

| Fonksiyon | Görevi |
|---|---|
| `tam_sayi_oku()` | Aralık kontrollü tam sayı girişi alır. |
| `renk_oku()` | R,G,B girdisini ve 0-255 sınırlarını kontrol eder. |
| `dosya_adi_oku()` | Dosya adı alır ve güvenli karakterleri doğrular. |
| `satranc_deseni()` | İki renkli satranç deseni üretir. |
| `cizgili_desen()` | Yatay veya dikey renk şeritleri üretir. |
| `gradyan_deseni()` | İki renk arasında doğrusal geçiş üretir. |
| `ppm_yaz()` | P3 başlığını ve piksel değerlerini dosyaya yazar. |
| `desen_olustur()` | Seçime göre uygun desen fonksiyonunu çağırır. |
| `main()` | Menü ve program akışını yönetir. |

## Testler

Temel fonksiyon testlerini proje ana klasöründe şu komutla çalıştırabilirsiniz:

```bash
python3 tests/test_ppm_generator.py
```

Testler satranç deseni renk sırasını, dikey şeritleri, gradyanın başlangıç/bitiş renklerini ve PPM başlığını kontrol eder.

## Sınırlamalar

- Görsel boyutu her kenarda en fazla 500 pikseldir.
- Çıktı PPM P3 metin biçimindedir; bazı görüntüleyiciler için ek uygulama gerekebilir.
- Renk kanalları bu proje kapsamında 0-255 aralığıyla sınırlandırılmıştır.

## Kaynakça

- Brookshear, J. G. *Computer Science: An Overview*. Chapter 1.4, Representing Information - Images and Color.
- Netpbm, **PPM Format Specification**: https://netpbm.sourceforge.net/doc/ppm.html
- Bursa Teknik Üniversitesi, **BLM101 Dönem Projesi Genel Yönergesi**, Proje 2.
