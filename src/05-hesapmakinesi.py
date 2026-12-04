print("\n--- Uygulama:Hesap Makinesi ---")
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