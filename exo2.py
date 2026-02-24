liste_depart = [" alice ", "BOB", " charlie", "ALICE", " Eve", "DAN"]

nouvelle_liste = []

print(liste_depart)

for valeur in liste_depart :
    nom = valeur.strip().lower() 

    if nom == "eve" :
        break
    
    if nom not in nouvelle_liste :
        nouvelle_liste.append(nom)

print("Nouvelle liste : ", nouvelle_liste)
     
  
    
