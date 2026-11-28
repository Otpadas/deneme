#Mükemmel Sayı : Bir pozitif sayı kendisi hariç bölenlerinin toplamına eşit olması durumu

sayi = int(input("Sayınızı giriniz: "))

if sayi <= 1:
    print("Lütfen 1'den büyük bir sayı seçiniz.")
else:
    bolen = 1 
    toplam = 0
    while bolen < sayi:
        if sayi % bolen == 0:
            toplam += bolen
        bolen += 1

    if toplam == sayi:
        print(f"Sayınız: {sayi} bir MÜKEMMEL sayıdır.")
    else:
        print(f"Sayınız: {sayi} mükemmel bir sayı değildir.")

#for için kod: (aynı)

sayi = int(input("Sayınızı giriniz: "))

if sayi <= 1:
    print("Lütfen 1'den büyük bir sayı giriniz.")
else:
    toplam = 0

    for i in range(1, sayi):
        if sayi % i == 0:
            toplam += i

    if toplam == sayi:
        print(f"Sayınız: {sayi} bir MÜKEMMEL sayıdır.")
    else:
        print(f"Sayınız: {sayi} bir mükemmel sayı değildir.")
