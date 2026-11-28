iz_orani = 0
ram_kapasite = 100
calinan_veri = 0
bakiye = 0

while iz_orani <= 100 and ram_kapasite >= 0:
    dot = 1
    print("=" * 60)
    print(f"SİSTEM DURUMU | İzlenme:{iz_orani} | RAM:{ram_kapasite} | Veri:{calinan_veri} | Bakiye:{bakiye}TL")
    print("-" * 60)
    print("[1] Port Taraması Yap (RAM: -10, İzlenme: +10)")
    print("[2] Veri Paketi İndir (RAM: -20, İzlenme: +15, Veri: +15 GB)")
    print("[3] İzleri Temizle (RAM: -30, İzlenme: -25)")
    print("[4] Verileri Sat (1 GB = 50 TL)")
    print("[5] RAM Takviyesi Satın Al (500 TL = +30 RAM)")
    print("[6] Sistemden Kaç ve Oturumu Kapat")
    print("=" * 60)
    
    secim = int(input("Seçiminiz: "))
    
    if secim == 1:
        ram_kapasite -= 10
        iz_orani += 10
        for i in range(1, 4):
            dot += 1
            print(f"Port taranıyor{'.' * dot}")
            
    elif secim == 2:
        calinan_veri += 15
        ram_kapasite -= 20
        iz_orani += 15
        for i in range(1, 4):
            dot += 1
            print(f"Paket indiriliyor{'.' * dot}")
            
    elif secim == 3:
        ram_kapasite -= 30
        iz_orani -= 25
        if iz_orani < 0:
            iz_orani = 0
        for i in range(1, 4):
            dot += 1
            print(f"Log dosyaları temizleniyor{'.' * dot}")
        print("İzler silindi.")
        
    elif secim == 4:
        if calinan_veri > 0:
            kazanc = calinan_veri * 50
            bakiye += kazanc
            print(f"{calinan_veri} GB veri satıldı. {kazanc} TL hesaba yatırıldı.")
            calinan_veri = 0
        else:
            print("Satılacak veri yok.")
            
    elif secim == 5:
        if bakiye >= 500:
            bakiye -= 500
            ram_kapasite += 30
            print("RAM takviyesi yapıldı. (+30 RAM)")
        else:
            print(f"Yetersiz bakiye. RAM takviyesi 500 TL. Mevcut bakiye: {bakiye} TL")
            
    elif secim == 6:
        print(f"Sistemden kaçtın. Toplam Bakiye: {bakiye} TL")
        break
        
    else:
        print("Geçersiz seçim.")

if iz_orani > 100:
    print("Siber polis izini buldu. Yakalandın.")
elif ram_kapasite < 0:
    print("RAM tükendi. Sistem patladı.")


