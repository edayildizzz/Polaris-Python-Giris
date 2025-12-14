x = float(input("x nedir? "))
y = float(input("y nedir? "))

toplam = x + y
carpim = x * y

if(x>=y):
    fark = x - y
    bolum = x / y
else:
    fark = y - x
    bolum = y / x

print(f"Sayilarin toplamı: {toplam} farki: {fark}, carpimi: {carpim}, bolumu: {bolum}")



