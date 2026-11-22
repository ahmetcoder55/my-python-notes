# ==========================================
# 02 - Koşullu İfadeler (If - Elif - Else)
# ==========================================

print("--- 1. Temel If-Else Kullanımı ---")
not_degeri = 75

if not_degeri >= 50:
    print(f"Tebrikler, geçtin! Notun: {not_degeri}")
else:
    print(f"Maalesef kaldın. Notun: {not_degeri}")


print("\n--- 2. Çoklu Koşullar (If - Elif - Else) ---")
# Yaş gruplarına göre sınıflandırma yapalım
yas = 18

if yas < 13:
    print("Çocuk kategorisindesin.")
elif 13 <= yas < 18:
    print("Genç (Teenager) kategorisindesin.")
elif yas == 18:
    print("Tam sınırdayasın, artık yetişkinsin!")
else:
    print("Yetişkin kategorisindesin.")


print("\n--- 3. Mantıksal Operatörler (and, or, not) ---")
# and: Tüm koşulların True olması gerekir.
# or: Koşullardan en az birinin True olması yeterlidir.
# not: Koşulun sonucunu tersine çevirir (True -> False).

kullanici_adi_girildi = True
sifre_dogru = False

# and örneği
if kullanici_adi_girildi and sifre_dogru:
    print("Sisteme başarıyla giriş yaptın!")
else:
    print("Giriş başarısız: Kullanıcı adı veya şifre hatalı.")

# or örneği
hafta_sonu = True
tatil_gunu = False

if hafta_sonu or tatil_gunu:
    print("Bugün dinlenme günün, keyfine bak!")
else:
    print("Bugün okul veya iş günü, kolay gelsin.")

# not örneği
bakimda_mi = False
if not bakimda_mi:
    print("Sistem aktif ve çalışıyor.")


print("\n--- 4. Mini Uygulama: Ehliyet Kontrolü ---")
try:
    kullanici_yasi = int(input("Yaşını gir: "))
    sinav_gecti_mi = input("Ehliyet sınavını geçtin mi? (E/H): ").strip().upper()

    if kullanici_yasi >= 18 and sinav_gecti_mi == 'E':
        print("[+] Ehliyetini alabilirsin, hayırlı olsun!")
    elif kullanici_yasi >= 18 and sinav_gecti_mi == 'H':
        print("[-] Yaşın tutuyor ama önce sınavı geçmen gerekiyor.")
    else:
        print("[-] Üzgünüm, ehliyet almak için yaşın henüz tutmuyor.")
except ValueError:
    print("[-] Lütfen yaş için geçerli bir sayı gir!")