duree=int(input("Durée en secondes :"))
h=int(duree)//3600
min=(int(duree)% 3600)//60
sec=int(duree) % 60
print(f"la duree {h} h {min} min {sec} s")

