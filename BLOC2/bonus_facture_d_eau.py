vol=int(input("Volume en m³ :"))
if vol<0 :
    print("erreur")
if vol>0 and vol <= 6:
    apayer=6*2
    print(f"apayer : {apayer:.2f}DH")
elif vol>6 and vol<=20 :
    apayer=6*2+(vol-6)*5
    print(f"apayer : {apayer:.2f} DH")
elif vol>20 :
   apayer=(6*2)+(14*5)+(vol-20)*8
   print(f"apayer : {apayer:.2f} DH")
