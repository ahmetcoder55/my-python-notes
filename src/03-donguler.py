# ==========================================
# 03 - Döngüler (Loops: For ve While)
# ==========================================

print("--- 1. For Döngüsü ve Range Kullanımı ---")
# Belirli bir aralıkta (range) döngü kurmak için range(başlangıç, bitiş, artış_miktarı) kullanılır.
# Bitiş dahil değildir!

print("0'dan 4'e kadar sayılar:")
for i in range(5):  # Başlangıç belirtilmezse 0'dan başlar.
    print(i, end=" ")
print("\n")

print("2'den 10'a kadar 2'şer artan sayılar:")
for i in range(2, 11, 2):
    print(i, end=" ")
print("\n")


print("--- 2. Liste Üzerinde For Döngüsü (Iterating over Lists) ---")
meyveler = ["elma", "armut", "muz", "çilek"]

print("Manaptaki meyveler:")
for meyve in meyveler:
    print(f"- {meyve}")


print("\n--- 3. While Döngüsü ---")
# Koşul True olduğu sürece çalışmaya devam eder. Sonsuz döngüye (infinite loop) dikkat etmek gerekir!

sayac = 1
print("While ile geri sayım veya sayma:")
while sayac <= 3:
    print(f"Sayaç şu an: {sayac}")
    sayac += 1  # Sayacı artırmazsak döngü sonsuza kadar sürer!
print("Döngü bitti.")


print("\n--- 4. Döngü Kontrol Deyimleri: Break ve Continue ---")
print("Break örneği (5'i görünce dur):")
for sayi in range(1, 10):
    if sayi == 5:
        print("5'e ulaşıldı, döngü kırılıyor (break).")
        break
    print(sayi, end=" ")
print("\n")

print("Continue örneği (3'ü atla):")
for sayi in range(1, 6):
    if sayi == 3:
        print("3 atlandı (continue).")
        continue
    print(f"İşlenen sayı: {sayi}")


print("\n--- 5. Mini Uygulama: Şifre Tahmin Oyunu ---")
dogru_sifre = "python123"
hak_sayisi = 3

while hak_sayisi > 0:
    tahmin = input(f"Şifreyi gir (Kalan hak: {hak_sayisi}): ").strip()
    
    if tahmin == dogru_sifre:
        print("[+] Tebrikler, şifre doğru!")
        break
    else:
        hak_sayisi -= 1
        print("[-] Yanlış şifre.")
        
if hak_sayisi == 0:
    print("[x] Hakkın bitti, hesabın bloke oldu!")