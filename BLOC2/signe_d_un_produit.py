nbr1=int(input("Entrer le premier nombre :"))
nbr2=int(input("entrer le deuxieme nombre :"))
if nbr1==0 or nbr2==0:
    print("null")
elif ( nbr1<0 and nbr2>0) or  ( nbr1<0 and nbr2>0):
    print ("négatif") 
elif  (nbr1>0 and nbr2>0)or(nbr1<0 and nbr2<0):
    print ("positif")       