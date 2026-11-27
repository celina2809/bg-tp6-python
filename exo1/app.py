import json # slide 47 import dun module

# Liste de dictionnaires slide 32
students=[
{"matr":1000, "nom":"JOHN","prenom":"DOE", "note1":14, "note2":5},
{"matr":2000, "nom":"BOB", "prenom":"CARLTON","note1":7, "note2":1},
{"matr":3000, "nom":"RAYANE", "prenom":"SMITH", "note1":13, "note2":3}
]
def B (moyenne: float):
    if moyenne>=10 :return True # Condition slide 35-36

def C(students: list):
    # Boucle for : slide 36
    for i in range (3): 
        moy=(students[i]["note1"]+students[i]["note2"])/2
        #if/else slides 35-36
        if B(moy): print(str(students[i]["matr"])+": ADMIS")
        else : print(str(students[i]["matr"])+": AJOURNE")



def A(students: list):
    json_students=[]  # Liste vide (slide 26)
    # Boucle for slides 38 
    for student in students:
        moyenne = (student["note1"] + student["note2"]) / 2
        resultat = {
            "mat": student["matr"],
            "result": "ADMIS" if B(moyenne) else "AJOURNE"}
        json_students.append(resultat) # Ajouter un elment à une liste slide 27
    return json.dumps(json_students)  # Conversion d'une liste de dict en json slide 33




    