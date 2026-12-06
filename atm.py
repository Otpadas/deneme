sifre = "2580"
hak = 3
girilen = ""

while hak > 0 and girilen != sifre:
    girilen = input("Şifrenizi giriniz: ")
    if girilen != sifre:
        hak -= 1
        print(f"Yanlış şifre. Kalan hakkınız: {hak}")

if girilen != sifre:
    print("Kartınız bloke oldu.")
    exit()

print("Giriş başarılı.")

bakiye = 5000
cekilen = 0
yatirilan = 0
secim = ""

while secim != "4":
    print("-" * 30)
    print("1- Bakiye görüntüle")
    print("2- Para çek")
    print("3- Para yatır")
    print("4- Çıkış")
    print("-" * 30)

    secim = input("Seçiminiz: ")

    if secim == "1":
        print(f"Bakiyeniz: {bakiye} TL")

    elif secim == "2":
        miktar = int(input("Çekmek istediğiniz miktar: "))
        if miktar <= 0:
            print("Hatalı miktar.")
        elif miktar > bakiye:
            print("Bakiyeniz yetersiz.")
        elif miktar % 10 != 0:
            print("Sadece 10'un katlarını çekebilirsiniz.")
        else:
            bakiye -= miktar
            cekilen += miktar
            print(f"{miktar} TL çekildi. Kalan bakiye: {bakiye} TL")

    elif secim == "3":
        miktar = int(input("Yatırmak istediğiniz miktar: "))
        if miktar <= 0:
            print("Hatalı miktar.")
        else:
            bakiye += miktar
            yatirilan += miktar
            print(f"{miktar} TL yatırıldı. Yeni bakiye: {bakiye} TL")

    elif secim != "4":
        print("Yanlış seçim yaptınız.")

print("=" * 30)
print(f"Çekilen para:\t{cekilen} TL")
print(f"Yatırılan para:\t{yatirilan} TL")
print(f"Son bakiye:\t{bakiye} TL")
print("=" * 30)
print("Kartınızı almayı unutmayın.")

