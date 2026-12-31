import math
x1=float(input("Entrer la valeur de x1 :"))
y1=float(input("Entrer la valeur de y1 :"))
x2=float(input("Entrer la valeur de x2 :"))
y2=float(input("Entrer la valeur de y2 :"))
distance=math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print(f"distance : {distance:.2f}")