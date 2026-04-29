# -*- coding: utf-8 -*-
"""
Created on Wed Jan  7 18:58:58 2026

"""

lista1=[]
lista2=[]


while True:
    email=input('name.surname@unist.hr: ')
    if email=='.':
        break
    else:
        lista1.append(email)
   
        
def funkcija(lista1,lista2):
    
    for i in range(len(lista1)):
        a=lista1[i].split('@')[0]
        ime,prezime=a.split('.')
        
        if len(ime)<=10 and len(prezime)<=10:
            lista2.append(lista1[i])
    return lista2
    
    
print(funkcija(lista1,lista2))
