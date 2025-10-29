# basit_tahmin_oyunu_aciklamali.py
# Bu program, bilgisayarın rastgele tuttuğu sayıyı tahmin etmeye çalıştığın bir oyundur.

import random  # Rastgele sayı üretmek için random modülünü içe aktarıyoruz.

def oyun():
    # Oyunun başladığını belirten bir mesaj yazdırıyoruz.
    print("Bilgisayar 1 ile 100 arasında bir sayı tuttu. Tahmin etmeye çalış!")

    # Bilgisayar 1 ile 100 arasında rastgele bir sayı tutar.
    hedef = random.randint(1, 100)

    # Sonsuz döngü (while True) ile oyuncudan sürekli tahmin alınır.
    while True:
        # Kullanıcıdan tahmin girmesini isteriz. 'q' girerse oyundan çıkabilir.
        tahmin = input("Tahminin (çıkmak için 'q'): ")

        # Eğer kullanıcı 'q' girerse oyunu sonlandırıyoruz.
        if tahmin.lower() == 'q':  # lower() => büyük/küçük harf farkını önlemek için
            print(f"Oyun sonlandırıldı. Bilgisayarın sayısı {hedef} idi.")
            break  # Döngüyü bitirir (oyun biter)

        # Girilen değerin bir sayı olup olmadığını kontrol ediyoruz.
        if not tahmin.isdigit():  # eğer rakamlardan oluşmuyorsa
            print("Lütfen bir sayı gir veya 'q' ile çık.")
            continue  # döngünün başına dön (yeni giriş iste)

        # Artık emin olduğumuz için tahmini tam sayıya çeviriyoruz.
        tahmin = int(tahmin)

        # Kullanıcının tahmini ile bilgisayarın tuttuğu sayıyı karşılaştırıyoruz.
        if tahmin < hedef:
            print("Daha yüksek ⬆️")  # Tahmin küçükse, daha büyük denemesi gerektiğini söyler.
        elif tahmin > hedef:
            print("Daha düşük ⬇️")   # Tahmin büyükse, daha küçük denemesi gerektiğini söyler.
        else:
            print("Tebrikler! Bildin 🎉")  # Sayı doğruysa tebrik mesajı
            break  # Döngüyü bitir (oyun biter)

# Bu satır, dosya doğrudan çalıştırıldığında oyunun başlamasını sağlar.
# (başka bir dosyadan import edilirse otomatik çalışmaz)
if __name__ == "__main__":
    oyun()
