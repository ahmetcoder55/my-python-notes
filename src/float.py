# ==========================================
# 03 - Float (`float`) Veri Tipi
# ==========================================

fiyat = 199.956
indirim_orani = 0.15

indirimli_fiyat = fiyat * (1 - indirim_orani)
print("Ham sonuç:", indirimli_fiyat)
print("2 basamağa yuvarlanmış:", round(indirimli_fiyat, 2))
print(f"Formatlı gösterim: {indirimli_fiyat:.2f} TL")

# İnt ile float birlikte kullanıldığında sonuç float olur
print("Int + Float türü:", type(10 + 2.5))