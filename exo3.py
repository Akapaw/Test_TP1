def est_positif(a:int):
    if a>0:
        return True
    else:
        return False

def affiche_signe(a:int):
    if a>0:
        return "positif"
    elif a<0:
        return "négatif"
    else:
        return "nul"

def est_bissextile(annee:int):
    if (annee/4 == 0) and (annee%100 != 0):
        return True
    elif (annee%400 == 0):
        return True
    else:
        return False

