okul="kayseri fen lisesi"
print(type(okul))
tarih="1893"
sinif="10D"
print(okul+" "+tarih)
#Metin büyük küçük harf düzenleme
print(okul.upper())
#bütün fonksiyonların yanında () olur
print(sinif.lower())
print(okul.capitalize())
#string dilimleme
print(okul[0])
print(okul[0:3])
print("berracanveasyacankfl10d")
print(okul[3:])

for i in okul:
    print(i)
print(okul.split())
print(okul.replace("e","E"))
#Kaçış karakterleri
print("sınıf başkanımız \"vehbi\" ")
print("\t taş mektep \n 1893")
print(okul.startswith("b"))
print(okul.count("k"))
print(len(okul))
print(okul)
print(okul.strip())