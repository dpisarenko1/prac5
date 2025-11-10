n=int(input())
sik1=n//29 #ищем сколько будет сиклей в сумме
knat1=n-sik1*29 #ищем остаток в кнатах
gal=sik1//17 #ищем сколько галлеонов
sik2=sik1-gal*17 #ищем сколько сиклей
if gal!=0:
    print(gal,'галлеонов')
if sik2!=0:
    print(sik2,'сиклей')
if knat1!=0:
    print(knat1,'кнатов')
