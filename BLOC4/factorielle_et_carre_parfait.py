def factorielle(n):	
    f=1
    for i in range(2,n+1):
        f*=i
    return f
def est_carre_parfait(nombre):
    if nombre<0:
        return False
    i=0 
    while i*i<=nombre:
        if i*i==nombre:
            return True
        i+=1 
    return False     
print(factorielle(0))
print(factorielle(4))
print(factorielle(1))
print(est_carre_parfait(49))
print(est_carre_parfait(87))
print(est_carre_parfait(4))









    
