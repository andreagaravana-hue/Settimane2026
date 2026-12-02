r = 10
a = 40

print (f"Area of circle in radius {r}, and misures {a}")

result = 8.5

import math

print (round(math.pi,2))

a = 5

print(round(a,3))

print(f"{a:8.2f}")

print (f"{500:b}") #in binario, per esadecimale con :x

#sintassi più in breve

"""
[espressione (elemento)
for elemento in lista]
"""

numeri = [5, 6, 10, 12]

#costrusico una lista in cui ci sono i numeri incrementati di 1

numeri1 =  []

for n in numeri:
    numeri1.append(n+1)
print(numeri1)

#comprension:

numeri2 = []

numeri2 = [n+1 for n in numeri]

print(numeri2)