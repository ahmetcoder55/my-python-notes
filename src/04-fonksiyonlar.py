# ==========================================
# 04 - Fonksiyonlar (Functions)
# ==========================================

print("--- 1. Temel Fonksiyon Tanımlama ve Çağırma ---")
# def anahtar kelimesi ile fonksiyon tanımlanır.

def selamla(isim):
    print(f"Merhaba, {isim}! Python öğrenmeye hoş geldin.")

# Fonksiyonu çağırma (invocation)
selamla("Ahmet")
selamla("Ali")
selamla("Sevim")


print("\n--- 2. Değer Döndüren Fonksiyonlar (Return) ---")
# Fonksiyon içerisindeki sonucu dışarıya aktarmak için return kullanılır.

def kare_al(sayi):
    return sayi * sayi

sonuc = kare_al(5)
print(f"5'in karesi: {sonuc}")


print("\n--- 3. Varsayılan Parametreler (Default Arguments) ---")
def kullanici_bilgi_ver(ad, sehir="İstanbul"):
    print(f"Kullanıcı: {ad}, Yaşadığı Şehir: {sehir}")

kullanici_bilgi_ver("Mehmet", "Ankara")  # Şehir belirtildi
kullanici_bilgi_ver("Ayşe")             # Şehir varsayılan olarak "İstanbul" atanır


print("\n--- 4. Esnek Parametreler (*args ve **kwargs) ---")
# *args: Birden fazla pozisyonel argümanı tuple olarak alır.
def toplam_al(*sayilar):
    toplam = 0
    for s in sayilar:
        toplam += s
    return toplam

print("Sayıların toplamı:", toplam_al(10, 20, 30, 40))


print("\n--- 5. Anonim (Lambda) Fonksiyonlar ---")
# Tek satırlık, ismi olmayan küçük fonksiyonlardır.
# Yapısı: lambda parametre: ifade

kup_al = lambda x: x ** 3
print(f"4'ün küpü (lambda ile): {kup_al(4)}")


print("\n--- 6. Mini Uygulama: Basit Hesap Makinesi ---")
def hesapla(sayi1, sayi2, islem):
    if islem == "+":
        return sayi1 + sayi2
    elif islem == "-":
        return sayi1 - sayi2
    elif islem == "*":
        return sayi1 * sayi2
    elif islem == "/":
        if sayi2 == 0:
            return "Hata: Sıfıra bölme yapılamaz!"
        return sayi1 / sayi2
    else:
        return "Geçersiz işlem!"

print("Hesap Makinesi Testi (10 ve 5):")
print("Toplama:", hesapla(10, 5, "+"))
print("Çıkarma:", hesapla(10, 5, "-"))
print("Çarpma:", hesapla(10, 5, "*"))
print("Bölme:", hesapla(10, 5, "/"))