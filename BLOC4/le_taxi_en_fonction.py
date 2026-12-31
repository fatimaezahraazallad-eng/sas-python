def prix_course(prix,heure):
    if  (heure>=20 or heure<6):
        return prix*1.5  
    return prix
print (prix_course(12,20))
assert prix_course(0,0) == 0
assert prix_course(10,19) ==10
assert prix_course(10,20) ==15
assert prix_course(10,5) ==15
print("tout va bien ")

 
