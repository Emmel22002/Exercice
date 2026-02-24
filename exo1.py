"""
Exercice 1
"""
while True :
    try:
        age = input("Veuillez saisir votre âge : ")
        age = int(age)
    
        if age <= 0 :
            print("Age Invalide! Veuillez rééssayez")
            continue
    
    except ValueError :
        print("Valeur incorrect vous devez saisir un entier")
    
    else :
        break

if age < 18 :
    print("Accès refusé ! ")
elif age < 21:

    while True :
        membre = input("Veuillez donnez votre statut de membre (Oui ou Non) : ")
        if membre not in ["Oui", 'Non'] :
            print("Erreur veuillez rééssayez!")
            continue
        else :
            break
    
    if membre == "Non" :
        print("Accès autorisé, Bracelet ROUGE")
    else :
        print("Accès total, Bracelet VERT")
    
else :
     print("Accès total, Bracelet VERT")


   








    





