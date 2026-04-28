#

# sanlar = [1,2,3,4,5,6]

# miyweler = ['Alma','Almurt','Shabdal']
'''
sanlar = []

for i in range(3):
    s = int(input("San jazin: "))
    sanlar.append(s)

print(sanlar)

'''
'''
#==================================Funkcyalar==========================

Append

Insert

Remove

Pop

Clear

Index

Count

Sort

Reverse

Copy

Extend

Len

In
'''


#===========================Funkcyalardi Ameliy koriw===================


#APPEND
'''
sanlar = [1,2,3]

sanlar.append(4)

print(sanlar)
'''

#Remove
'''
sanlar = [1,2,3,2]

sanlar.remove(2)

print(sanlar) 
'''


#POP
'''
sanlar = [1,2,3]

sanlar.pop(1)

print(sanlar)
'''

#Clear
'''
sanlar = [1,2,3]

sanlar.clear()

print(sanlar)
'''

#Index
'''
sanlar = [10,20,30]

print(sanlar.index(20))
'''


#Count

'''sanlar = [1,2,2,3,2]

print(sanlar.count(2))'''



#sort

'''
sanlar = [9,6,4,7,3,1,5,4,2]

sanlar.sort()

print(sanlar)
'''

#reverse
'''
sanlar = [1,2,3]

sanlar.reverse()

print(sanlar)
'''


#Copy

'''
sanlar = [1,2,3]

sanlar.copy()

print(sanlar)
'''


#Extend
'''
a = [1,2,3]
b = [4,5,6]

a.extend(b)

print(a)
'''


#Len

'''
sanlar = [1,2,3,4,5,6,7]

print(len(sanlar))
'''




#In

'''
sanlar = [1,2,3]
print(4 in sanlar)
'''

#Copy ushin real misal
'''
a = [1,2,3]

b = a.copy()


b.append(4)

print(a)
print(b) 
'''






#=========================================================================

#--------------------Massivdegi manislerdi kesiw ham ozgerttiriw----------
'''
massiv = [start:stop]
'''


'''
sanlar = [10,20,30,40,50,60,70,80]

print(sanlar[1:4])
'''




#
'''
sanlar = [10,20,30,40,50,60,70,80]

print(sanlar[:3])   #Basi

print(sanlar[2:])   #Aqiri
'''

#
'''
sanlar = [10,20,30,40,50,60,70,80]

print(sanlar[::2])
'''

#
'''
sanlar = [10,20,30,40,50,60,70,80]


print(sanlar[::-1])
'''



#Elementti ozgerttiriw
'''
sanlar = [10,20,30,40,50,60,70,80]

sanlar[0] = 100

print(sanlar)
'''


#Birneshe elementti ozgerttiriw
'''
sanlar = [10,20,30,40,50,60,70,80]

sanlar[2:4] = [300,500]

print(sanlar)
'''


#Elementti kesiw
'''
sanlar = [10,20,30,40,50,60,70,80]


del sanlar [1:3]

print(sanlar)
'''


#Uliwmalastiriw



'''
[:] kesiw
[start:stop] araliq aliw
[::2] qadem
[::-1] artqa sanaw
= ozgerttiriw
del oshriw
'''









'''
Paydalanuwshidan 8 sandi qabillasin
qabillangan sanlardi listke saqlasin

listtegi birinshi 2 elementti shigarsin
ortasin,axirin.
'''


sanlar = []

for i in range(8):
    s = int(input("San jazin:"))
    sanlar.append(s)

print("Sanlar:", sanlar)
print("Birinshi eki sanlar:", sanlar[:2])
print("Oratadagi eki sanlar:", sanlar[3:5])
print("Aqirgi eki sanlar:", sanlar[-2:])



260662066262