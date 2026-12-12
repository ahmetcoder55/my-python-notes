# ==========================================
# 02 - Integer (`int`) Veri Tipi
# ==========================================

a = 15
b = 4

print("Toplam:", a + b)
print("Fark:", a - b)
print("Çarpım:", a * b)
print("Tam bölme:", a // b)     # Ondalıksız bölüm -> 3
print("Kalan (mod):", a % b)     # 15'in 4'e bölümünden kalan -> 3
print("Üs alma:", a ** 2)        # 15^2 -> 225

# String'den int'e dönüşüm
girdi = "42"
sayi = int(girdi)
print("Dönüşüm sonrası + 8:", sayi + 8)