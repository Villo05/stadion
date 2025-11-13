from Stadion import Stadion

stadionok_lista=[]

def beolvasas():
    b = open("stadionok.txt", "r", encoding="UTF-8")
    b.readline()
    sorok_lista=b.readlines()
    print(sorok_lista)
    print(type(sorok_lista))
    b.close()

    i=0
    while i<len(sorok_lista):
        sor=sorok_lista[i].strip().split(";")
        stadion=Stadion(sor[0],sor[1],int(sor[2]),sor[3],sor[4])
        stadionok_lista.append(stadion)
        i+=1



"""
1. Összesen hány stadion van New Yorkban? 

2. Mennyi az összes csapatszám? 

3. listázd ki azokat a stadionokat, amelyekben  1900.01.01 előtt volt az első mérkőzésük!

4. Hány olyan stadion van, amelyben 200 óta nem volt mérkőzés? 

5. Összesen hány csapat játszott Buffalo - ban?
"""

def elso_feladat():
    i=0
    db=0
    while i<len(stadionok_lista):
        print(stadionok_lista[i])
        if stadionok_lista[i].varos=="New York":
            db+=1
        i+=1
    return db

def masodik_feladat():
    i=0
    osszesen=0
    while i<len(stadionok_lista):
        osszesen += stadionok_lista[i].csap_szama
        i+=1
    return osszesen






