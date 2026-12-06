ad = str(input("Adınızı giriniz: ")).title()

toplam = 0
urun_sayisi = 0
secim = ""

while secim != "0":
    print("-" * 30)
    print("1- Çay\t\t15 TL")
    print("2- Kahve\t65 TL")
    print("3- Tost\t\t90 TL")
    print("4- Kek\t\t55 TL")
    print("5- Limonata\t45 TL")
    print("0- Siparişi bitir")
    print("-" * 30)

    secim = input("Ne istersiniz? ")
    fiyat = 0

    if secim == "1":
        fiyat = 15
    elif secim == "2":
        fiyat = 65
    elif secim == "3":
        fiyat = 90
    elif secim == "4":
        fiyat = 55
    elif secim == "5":
        fiyat = 45
    elif secim != "0":
        print("Menüde böyle bir şey yok.")

    if fiyat > 0:
        adet = int(input("Kaç tane? "))
        if adet <= 0:
            print("Hatalı adet girdiniz.")
        else:
            toplam += fiyat * adet
            urun_sayisi += adet
            print(f"Sepete eklendi. Şu anki toplam: {toplam} TL")

if urun_sayisi == 0:
    print("Sipariş vermediniz. İyi günler.")
    exit()

ogrenci = str(input("Öğrenci misiniz? (Evet/Hayır): ")).lower()
indirim = 0
if ogrenci == "evet":
    indirim = toplam * 0.10

kupon = str(input("Kupon kodunuz var mı? (yoksa hayır yazın): ")).upper()
kupon_indirim = 0
if kupon == "KAMPUS50":
    if toplam >= 150:
        kupon_indirim = 50
        print("Kupon uygulandı.")
    else:
        print("Kupon 150 TL üstü siparişlerde geçerli.")
elif kupon != "HAYIR":
    print("Geçersiz kupon.")

son_fiyat = toplam - indirim - kupon_indirim

odeme = float(input(f"Ödenecek tutar {son_fiyat:.2f} TL. Ne kadar veriyorsunuz? "))
while odeme < son_fiyat:
    print("Para yetmiyor.")
    odeme = float(input("Tekrar giriniz: "))

para_ustu = odeme - son_fiyat

print("=" * 30)
print(f"Müşteri:\t{ad}")
print(f"Ürün sayısı:\t{urun_sayisi}")
print(f"Toplam:\t\t{toplam:.2f} TL")
print(f"İndirim:\t{indirim + kupon_indirim:.2f} TL")
print(f"Ödenecek:\t{son_fiyat:.2f} TL")
print(f"Para üstü:\t{para_ustu:.2f} TL")
print("=" * 30)
print("Afiyet olsun!")

