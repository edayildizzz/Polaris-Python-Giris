def main():
   sayi = float(input("Sayi giriniz: "))
   sonuc = pozitifmi(sayi)
   print(sonuc)

def pozitifmi(n):
   if n > 0:
      return "Pozitif"
   elif n < 0:
      return "Negatif"
   else:
      return "Sifir"


main()