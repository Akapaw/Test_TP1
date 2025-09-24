import exo3
import constantes
import random

def main():
    i=int(15)
    r=exo3.est_positif(i)
    a=exo3.affiche_signe(i)

    print(r)
    print(a)

    annee=constantes.valeur()
    print(annee)
    n=exo3.est_bissextile(annee)

    print(n)


main()