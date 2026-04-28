#Jamlengen sikllar haqqinda tusinik
#Massiv ham oni jaratiw
#Massivlerdi aniqlaw

#(nested loops) sikllar

'''for i in range(6):
    for j in range(2):
        print("Hello")'''

'''for i in range(1,6):
    for j in range(1,6):
        print(i,j)'''

'''for b in range(1,4):
    for e in range(1,3):
        print(b,e)'''

'''for i in range(1,4):
    for j in range(1,3):
        if j == 2:
            break
        print(i,j)'''

'''for i in range(1,4):
    for j in range(1,4):
        if j == 2:
            continue
        print(i,j)'''

'''duris_san = 7
tawildi = False
for basqish in range(1,5):
    print(f"{basqish}-basqish baslandi")
    for urinis in range(1,4):
        san = int(input(f"{urinis}-urinis"))
        if san == duris_san:
            print("Tawdiniz!")
            tawildi = True
            break
        else:
            print("Qate")
    if tawildi:
        break
if not tawildi:
    print("Oyin jumaqlandi")'''


'''duris_san = 7
tawildi = False
for basqish in range(1,5):
    print(f"{basqish}-basqish baslandi")
    for urinis in range(1,4):
        san = int(input(f"{urinis}-urinis"))
        if san == duris_san:
            print("Tawdiniz!")
            tawildi = True
            continue
        else:
            print("Qate")
    if tawildi:
        continue
if not tawildi:
    print("Oyin jumaqlandi")'''

'''for i in range(1,7):
    print(i, i, i)'''



duris_san = 7
tawildi = False
basqish_sani = int(input("Basqish sanin kirgiz: "))
for basqish in range(1, basqish_sani + 1):
    print(f"{basqish}-basqish baslandi")
    for urinis in range(1, 4):
        san = int(input(f"{urinis}-urinis: "))
        if san == duris_san:
            print("Tawdiniz!")
            tawildi = True
            break
        else:
            print("Qate")
    if tawildi:
        break
if not tawildi:
    print("Oyin jumaqlandi")


















































