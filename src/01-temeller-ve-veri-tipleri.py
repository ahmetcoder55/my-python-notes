# ==========================================
# 01 - Temel Veri Tipleri ve Değişkenler
# ==========================================

# 1. Değişken Tanımlama ve Temel Tipler
# Python dinamik tipli bir dildir, tür belirtmene gerek yoktur.
name = "Ali"          # str (String / Metin)
age = 34                # int (Integer / Tam sayı)
height = 1.75           # float (Ondalıklı sayı)
is_developer = True     # bool (Boolean / True-False)

print("--- Değişken Bilgileri ---")
print("İsim:", name, "| Türü:", type(name))
print("Yaş:", age, "| Türü:", type(age))
print("Boy:", height, "| Türü:", type(height))
print("Geliştirici mi?:", is_developer, "| Türü:", type(is_developer))

# 2. String (Metin) İşlemleri ve F-String Kullanımı
print("\n--- String İşlemleri ---")
greeting = f"Selam {name}, yaşın {age} ve boyun {height}m."
print(greeting)
print("İsmin büyük harfle yazılışı:", name.upper())
print("Karakter sayısı:", len(name))

# 3. Tür Dönüşümleri (Type Casting)
print("\n--- Tür Dönüşümleri ---")
str_number = "55"
converted_number = int(str_number)  # String'i int'e çevirdik
print("Dönüştürülmüş sayı:", converted_number, "| Yeni Türü:", type(converted_number))

# 4. Kullanıcıdan Veri Alma (Input)
# Not: input() fonksiyonu her zaman string (str) döner!
print("\n--- Kullanıcı Girdisi ---")
user_input = input("Favori programlama dilini gir: ")
print(f"Demek {user_input} seviyorsun! Harika bir seçim.")