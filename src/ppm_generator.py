"""
BLM101 Bilgisayar Muhendisligine Giris - Donem Projesi
Proje 2: Python ile PPM Formatinda Gorsel Uretici (Pixel Art Generator)

Ogrenci: Ersin Polat
Ogrenci No: 23360859701

Program, kullanicinin sectigi desene (satranc, cizgili, gradyan) gore
metin tabanli P3 turunde bir .ppm resim dosyasi uretir.
Piksel yapisi: pikseller[satir][sutun] = (R, G, B), her biri 0-255.
"""

from pathlib import Path
import re

# Tum ciktlari, program hangi klasorden calistirilirsa calistirilsin,
# proje ana dizinindeki ornek_ciktilar klasorune kaydet.
PROJE_DIZINI = Path(__file__).resolve().parent.parent
CIKTI_DIZINI = PROJE_DIZINI / "ornek_ciktilar"


# ---------------------------------------------------------------------------
# 1. GIRDİ (INPUT) FONKSIYONLARI
# ---------------------------------------------------------------------------

def tam_sayi_oku(mesaj, en_kucuk, en_buyuk):
    """Belirtilen aralikta tam sayi ister; hatali giriste tekrar sorar."""
    while True:
        giris = input(mesaj).strip()
        try:
            sayi = int(giris)
        except ValueError:
            print("  Hata: Lutfen bir tam sayi giriniz.")
            continue
        if en_kucuk <= sayi <= en_buyuk:
            return sayi
        print(f"  Hata: Deger {en_kucuk} ile {en_buyuk} arasinda olmalidir.")


def renk_oku(mesaj):
    """R,G,B biciminde renk okur; her kanalin 0-255 araliginda olmasini denetler."""
    while True:
        giris = input(mesaj).strip()
        parcalar = giris.replace(" ", "").split(",")
        if len(parcalar) != 3:
            print("  Hata: Renk R,G,B biciminde girilmelidir. Ornek: 255,0,0")
            continue
        try:
            r, g, b = (int(parca) for parca in parcalar)
        except ValueError:
            print("  Hata: R, G ve B degerleri tam sayi olmalidir.")
            continue
        if all(0 <= deger <= 255 for deger in (r, g, b)):
            return (r, g, b)
        print("  Hata: Her renk degeri 0 ile 255 arasinda olmalidir.")


def dosya_adi_oku():
    """Guvenli ve basit bir cikti dosyasi adi alir."""
    while True:
        ad = input("Dosya adi (uzantisiz, ornek: resim): ").strip()
        if not ad:
            return "resim"
        if ad.lower().endswith(".ppm"):
            ad = ad[:-4]
        if re.fullmatch(r"[A-Za-z0-9_-]+", ad):
            return ad
        print("  Hata: Yalnizca Ingilizce harf, rakam, _ ve - kullaniniz.")


# ---------------------------------------------------------------------------
# 2. DESEN URETEN FONKSIYONLAR
#    Her fonksiyon satirlardan olusan 2 boyutlu bir piksel listesi dondurur.
# ---------------------------------------------------------------------------

def satranc_deseni(genislik, yukseklik, renk1, renk2, kare_boyutu):
    """Iki rengi kare hucrelerde donusumlu kullanarak satranc deseni uretir."""
    pikseller = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            if (x // kare_boyutu + y // kare_boyutu) % 2 == 0:
                satir.append(renk1)
            else:
                satir.append(renk2)
        pikseller.append(satir)
    return pikseller


def cizgili_desen(genislik, yukseklik, renkler, yatay):
    """Renkleri esit yatay veya dikey seritler halinde yerlestirir."""
    serit_sayisi = len(renkler)
    pikseller = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            if yatay:
                indeks = y * serit_sayisi // yukseklik
            else:
                indeks = x * serit_sayisi // genislik
            satir.append(renkler[indeks])
        pikseller.append(satir)
    return pikseller


def gradyan_deseni(genislik, yukseklik, renk1, renk2, yatay):
    """Iki RGB rengi arasinda yatay veya dikey dogrusal gecis uretir."""
    pikseller = []
    for y in range(yukseklik):
        satir = []
        for x in range(genislik):
            if yatay:
                t = x / (genislik - 1) if genislik > 1 else 0
            else:
                t = y / (yukseklik - 1) if yukseklik > 1 else 0
            r = round(renk1[0] + (renk2[0] - renk1[0]) * t)
            g = round(renk1[1] + (renk2[1] - renk1[1]) * t)
            b = round(renk1[2] + (renk2[2] - renk1[2]) * t)
            satir.append((r, g, b))
        pikseller.append(satir)
    return pikseller


# ---------------------------------------------------------------------------
# 3. PPM DOSYASI YAZMA
# ---------------------------------------------------------------------------

def ppm_yaz(dosya_yolu, pikseller):
    """Piksel matrisini P3 PPM dosyasina yazar ve temel boyut kontrolu yapar."""
    if not pikseller or not pikseller[0]:
        raise ValueError("Piksel matrisi bos olamaz.")

    yukseklik = len(pikseller)
    genislik = len(pikseller[0])
    if any(len(satir) != genislik for satir in pikseller):
        raise ValueError("Tum piksel satirlari ayni genislikte olmalidir.")

    with open(dosya_yolu, "w", encoding="ascii") as dosya:
        dosya.write("P3\n")
        dosya.write(f"{genislik} {yukseklik}\n")
        dosya.write("255\n")
        for satir in pikseller:
            degerler = []
            for r, g, b in satir:
                degerler.extend([str(r), str(g), str(b)])
            dosya.write(" ".join(degerler) + "\n")


# ---------------------------------------------------------------------------
# 4. MENU VE ANA PROGRAM AKISI
# ---------------------------------------------------------------------------

def desen_menusu_goster():
    """Kullanilabilir desen seceneklerini ekrana yazdirir."""
    print("\n=== PPM Piksel Sanati Uretici ===")
    print("1 - Satranc Tahtasi Deseni")
    print("2 - Renkli Bayrak / Cizgili Desen")
    print("3 - Iki Renk Arasi Gradyan (Gecis)")
    print("0 - Cikis")


def yon_sor():
    """1 secilirse yatay, 2 secilirse dikey yon dondurur."""
    secim = tam_sayi_oku("Yon (1 - Yatay, 2 - Dikey): ", 1, 2)
    return secim == 1


def desen_olustur(secim, genislik, yukseklik):
    """Secilen desene uygun girdileri alir ve ilgili fonksiyonu calistirir."""
    if secim == 1:
        renk1 = renk_oku("1. renk (R,G,B): ")
        renk2 = renk_oku("2. renk (R,G,B): ")
        kare = tam_sayi_oku("Kare boyutu (piksel): ", 1, max(genislik, yukseklik))
        return satranc_deseni(genislik, yukseklik, renk1, renk2, kare)

    if secim == 2:
        adet = tam_sayi_oku("Kac renk (serit) olsun? (2-10): ", 2, 10)
        renkler = []
        for i in range(adet):
            renkler.append(renk_oku(f"{i + 1}. renk (R,G,B): "))
        yatay = yon_sor()
        return cizgili_desen(genislik, yukseklik, renkler, yatay)

    renk1 = renk_oku("Baslangic rengi (R,G,B): ")
    renk2 = renk_oku("Bitis rengi (R,G,B): ")
    yatay = yon_sor()
    return gradyan_deseni(genislik, yukseklik, renk1, renk2, yatay)


def main():
    """Ana dongu: menu, boyutlar, desen, dosya adi ve PPM kaydi."""
    CIKTI_DIZINI.mkdir(parents=True, exist_ok=True)

    while True:
        desen_menusu_goster()
        secim = tam_sayi_oku("Seciminiz: ", 0, 3)
        if secim == 0:
            print("Program sonlandirildi.")
            break

        genislik = tam_sayi_oku("Genislik (piksel, 1-500): ", 1, 500)
        yukseklik = tam_sayi_oku("Yukseklik (piksel, 1-500): ", 1, 500)
        pikseller = desen_olustur(secim, genislik, yukseklik)
        dosya_adi = dosya_adi_oku()
        dosya_yolu = CIKTI_DIZINI / f"{dosya_adi}.ppm"
        ppm_yaz(dosya_yolu, pikseller)
        print(f"\n'{dosya_yolu.relative_to(PROJE_DIZINI)}' olusturuldu ({genislik}x{yukseklik} piksel).")


if __name__ == "__main__":
    main()
