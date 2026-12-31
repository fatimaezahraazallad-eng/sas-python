prix=int(input("Prix au compteur :"))
heure=int(input("Heure (0 à 23) :"))
apayer=prix
if heure >23 or heure<0 or prix<0:
    print("erreur")
elif heure>=20 or heure<6:
    apayer=prix*1.5
    print (f"a payer : {apayer:.2F} DH" )
elif heure<20 or heure>=6 :
    apayer=prix
    print (f"a payer : {apayer:.2F} DH" )
