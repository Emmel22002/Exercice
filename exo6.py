


identifiants = set()
compteurA = 0
compteurB = 0
dico = {"candidatA" : 0, "candidatB" : 0}

while True :
    
    try :
        identifiant = input("Veuillez saisir votre identifiant : ")
        identifiant = int(identifiant)
        if identifiant < 0 :
            print("Nombre Invalide ! Veuillez rééssayez ! ")
            continue
    except ValueError :
        print("Vous deviez forcément saisir un entier ")

    try :
        candidat = input("Veuillez saisir votre candidat (A ou B) : ")
       
        if candidat not in ["A", "B"] :
            print("Valeur incorrect ! Veuillez votez l'un des deux ! ")
            continue
    except ValueError :
        print("Vous deviez forcément saisir une des deux lettres! ")

    #verification

    if identifiant in identifiants :
        print("Déjà voté")
        Resultats = "Refusé"
    else :
        identifiants.add(identifiant)
        Resultats = "Accepté"

        if candidat == "A" :
            compteurA +=1
            dico["candidatA"] +=1  
        else :    
            compteurB +=1
            dico["candidatB"] +=1  

    #demande de la phrase finale pour arrêter 

    try:
        phrase = input("Tapez 'fin' pour arrêter ou appuyez sur Entrée pour continuer : ")

        if phrase == "fin":
            break
        else:
            continue

    except ValueError:
        print("Vous devez forcément saisir la phrase")

print("ID      Candidat          Résultats")
for identifiant in identifiants:
    print("{}        {}                 {}".format(identifiant, candidat, Resultats))

#  Affichage du gagnant
if compteurA > compteurB:
    print("A gagne avec", compteurA, "voix")
elif compteurB > compteurA:
    print("B gagne avec", compteurB, "voix")
else:
    print("Égalité")

    

