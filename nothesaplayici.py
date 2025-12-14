sinavnotu = int(input("Sinav notunuzu giriniz: "))

if sinavnotu >= 50 and sinavnotu <= 100:
    print("Gecti")
elif sinavnotu  >= 0 and sinavnotu < 50:
    print("Kaldi")
else:
    print("Girdiğiniz not gecersiz")