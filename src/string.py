# ==========================================
# 01 - String (`str`) Veri Tipi
# ==========================================

metin = "Python Öğreniyorum"

# Temel bilgiler ve metotlar
print("Uzunluk:", len(metin))
print("Büyük harf:", metin.upper())
print("Küçük harf:", metin.lower())
print("Kelime ayırma:", metin.split())
print("Yer değiştirme:", metin.replace("Python", "Py"))

# İndeksleme ve dilimleme (slicing)
print("İlk karakter:", metin[0])
print("Son karakter:", metin[-1])
print("İlk 6 karakter:", metin[:6])

# F-string ve boşluk temizleme
kullanici = "  ahmet  "
temiz_isim = kullanici.strip().capitalize()
print(f"Hoş geldin, {temiz_isim}!")