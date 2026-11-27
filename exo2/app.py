import json # slide 47 import dun module

# Liste de dictionnaires slide 32
C = [
    {"nom": "compte1", "solde": 23000.0},
    {"nom": "compte2", "solde": 64090.0},
    {"nom": "compte3", "solde": 6550.0},
    {"nom": "compte4", "solde": 70.0},
    {"nom": "compte5", "solde": 129000.0},
]

def deposer(c: dict, somme: float) -> str:
    #if slides 35-36
    if somme > 0:
        # modification d'une valeur d'un dict slide 31
        c["solde"] += somme
        # Création d'un dict et convertir en json slide 33
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})

def retirer(c: dict, somme: float) -> str:
    if somme > 0 and c["solde"] >= somme: #AND logique slides 34-36
        c["solde"] -= somme
        # Retourner  sous format json slide 33
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})

def afficher(c: list) -> str:
    total = 0.0 # Init dune var slide 24
    # Boucle for slides 38 
    for compte in c:
        total += compte["solde"]
    print(total)
    return json.dumps({"total": total})

def filtre1000(c: list) -> str:
    comptes_filtres = []
    for compte in c:
        if compte["solde"] >= 1000: #if/else slides 35-36
            comptes_filtres.append({"compte": compte["nom"], "solde": compte["solde"]})
    return json.dumps(comptes_filtres)

def trier_decroissant(c: list) -> str:
    comptes_tries = c.copy() 
    #pour copy et sort cest des notions de base 
    comptes_tries.sort(key=lambda compte: compte["solde"], reverse=True)
    return json.dumps(comptes_tries)

#POUR TESTER 
if __name__ == "__main__":
    print(deposer(C[0], 200.0))
    print(retirer(C[1], 300.0))
    print(afficher(C))
    print(filtre1000(C))
    print(trier_decroissant(C))