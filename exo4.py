logs  = ["user:admin:fail", 
        "user:lucas:success",
        "user:admin:fail", 
        "user:admin:fail", 
        "user:lucas:fail"]

dico = {}

for log in logs :
    connection = log.split(":")
    utilisateur = connection[1]
    statut = connection[2]

    if statut == "fail" :
        if utilisateur not in dico :
            dico[utilisateur] = 1
        else :
            dico[utilisateur] += 1

print(dico)



blacklist = []

for  cle, valeur  in dico.items() :
    if valeur >=3 :
        blacklist.append(cle)

print(blacklist)