article=input("Article :")
prix=float(input("le Prix :"))
Quantite=int(input("Quantité :"))
remise=float(input("Remise en % :" ))
total=prix*Quantite
Remise = (total *remise)/ 100.
apayer=total-Remise
print(f"total : {total:.2f} DH")
print(f"Remise : {Remise:.2f} DH")
print(f"À payer :  {apayer:.2f} DH")