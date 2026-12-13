print("=" * 50)
print("          MAÇ BİLETİ HESAPLAMA SİSTEMİ")
print("=" * 50)

print("Maç türü:")
print("1 - Standart lig maçı")
print("2 - Derbi / büyük maç")

mac_turu = input("Maç türünü seçin (1 veya 2): ").strip()

if mac_turu != "1" and mac_turu != "2":
    print("Geçersiz maç türü.")
else:
    print()
    print("Tribün kategorileri:")
    print("1  - Loca Koltuk")
    print("2  - VIP 100")
    print("3  - VIP 101 - 126")
    print("4  - 1. Kategori")
    print("5  - 2. Kategori")
    print("6  - 3. Kategori")
    print("7  - 4. Kategori")
    print("8  - 5. Kategori")
    print("9  - 6. Kategori")
    print("10 - Doğu Üst (415-416)")
    print("11 - Doğu Üst (414-417)")
    print("12 - Doğu Üst (413-418)")
    print("13 - 7. Kategori")
    print("14 - 8. Kategori")
    print("15 - Misafir Tribünü")

    secim_metni = input("Tribün seçiminiz (1-15): ").strip()

    if not secim_metni.isdigit():
        print("Tribün seçimi sayı olmalıdır.")
    else:
        secim = int(secim_metni)

        if secim < 1 or secim > 15:
            print("Böyle bir tribün seçeneği yok.")
        else:
            # Standart maç fiyatları için aralığın ortalaması kullanılır.
            # Loca fiyatı için örnek olarak aralığın ortası olan 32500 TL alınmıştır.
            if secim == 1:
                tribün = "Loca Koltuk"
                standart_fiyat = 32500
                derbi_fiyat = 100000
            elif secim == 2:
                tribün = "VIP 100"
                standart_fiyat = 17500
                derbi_fiyat = 55000
            elif secim == 3:
                tribün = "VIP 101 - 126"
                standart_fiyat = 15000
                derbi_fiyat = 50000
            elif secim == 4:
                tribün = "1. Kategori"
                standart_fiyat = 5125
                derbi_fiyat = 18950
            elif secim == 5:
                tribün = "2. Kategori"
                standart_fiyat = 4550
                derbi_fiyat = 16750
            elif secim == 6:
                tribün = "3. Kategori"
                standart_fiyat = 4100
                derbi_fiyat = 14950
            elif secim == 7:
                tribün = "4. Kategori"
                standart_fiyat = 3750
                derbi_fiyat = 12000
            elif secim == 8:
                tribün = "5. Kategori"
                standart_fiyat = 3375
                derbi_fiyat = 10500
            elif secim == 9:
                tribün = "6. Kategori"
                standart_fiyat = 3000
                derbi_fiyat = 8750
            elif secim == 10:
                tribün = "Doğu Üst (415-416)"
                standart_fiyat = 3250
                derbi_fiyat = 9950
            elif secim == 11:
                tribün = "Doğu Üst (414-417)"
                standart_fiyat = 3000
                derbi_fiyat = 8750
            elif secim == 12:
                tribün = "Doğu Üst (413-418)"
                standart_fiyat = 2750
                derbi_fiyat = 7500
            elif secim == 13:
                tribün = "7. Kategori"
                standart_fiyat = 1325
                derbi_fiyat = 3250
            elif secim == 14:
                tribün = "8. Kategori"
                standart_fiyat = 1112.5
                derbi_fiyat = 2950
            else:
                tribün = "Misafir Tribünü"
                standart_fiyat = 1112.5
                derbi_fiyat = 2950

            if mac_turu == "1":
                mac_adi = "Standart lig maçı"
                fiyat = standart_fiyat
            else:
                mac_adi = "Derbi / büyük maç"
                fiyat = derbi_fiyat

            print()
            print("Seçilen maç:", mac_adi)
            print("Seçilen tribün:", tribün)
            print(f"Bilet fiyatı: {fiyat:.2f} TL")

            adet_metni = input("Kaç bilet almak istiyorsunuz? ").strip()

            while not adet_metni.isdigit() or int(adet_metni) < 1:
                print("Lütfen en az 1 olacak şekilde tam sayı girin.")
                adet_metni = input("Kaç bilet almak istiyorsunuz? ").strip()

            adet = int(adet_metni)
            toplam = fiyat * adet

            print()
            print("=" * 35)
            print("           MAÇ BİLETİ FİŞİ")
            print("=" * 35)
            print("Maç türü:", mac_adi)
            print("Tribün:", tribün)
            print("Bilet adedi:", adet)
            print(f"Birim fiyat: {fiyat:.2f} TL")
            print(f"Toplam tutar: {toplam:.2f} TL")
            print("=" * 35)

            for sira in range(1, adet + 1):
                print(f"{sira}. bilet hazırlandı.")

print()
print("Bilet sistemi sona erdi.")
