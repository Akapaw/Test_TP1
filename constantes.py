import math
import random

def valeur():
    a=random.randint(1,2000)
    sin_a=math.sin(a)

    if sin_a<0:
        print("le signe du sinus est positif") 
    else:
        print("Le signe de ce sinus est négatif")

    return a