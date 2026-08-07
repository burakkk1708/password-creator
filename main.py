import random
karakterler="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
sifre_uzunlugu = int(input("şifre uzunluğunu girin"))
sifre = ""
for i in range(sifre_uzunlugu):
    sifre+= random.choice(karakterler)
print("oluşturulan şifre:", sifre)    
