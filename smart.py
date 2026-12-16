# total = int (input("entrez duree en seconde : "))
# heure = total // 3600
# minutes = (total % 3600)// 60
# second = total % 60
# print(f"{heure}h {minutes}m {second}s")


# name_stagiaire = input("nom du stagiaire:")
# age_stagiaire = int(input("age du stagiaire :"))
# filiere_stagiaire =input("filiere du stagiaire:")
# note_stagiaire = float(input("note du stagiaire:"))

# stagiaire_info ={
#     "nom": name_stagiaire,
#     "age": age_stagiaire,
#     "filiere": filiere_stagiaire,
#     "note": note_stagiaire,   
# }
# print("informations du stagiaire")
# for key, value in stagiaire_info.items():
#     print(f"{key} : {value}")

# age= 10
# a_carte =True
# if age>=18 and a_carte:
#     print("acces autorisé")
# if age<18 and a_carte:
#     print("acces non autorise") 

# 

# 


nombre_mystere = 18
nombre_de_saisi = 0

while nombre_mystere :
    nombre_utilisateur = int(input("entrez le nombre mystere: "))
    nombre_de_saisi += 1

    if nombre_utilisateur > nombre_mystere:
        print("ce nombre est trop grand")
    elif nombre_utilisateur < nombre_mystere:
        print("ce nombre est trop petit")
    else:
        break
        
print("bravo! vous aviez trouvé le nombre mystere")
print("vous aviez saisie :", nombre_de_saisi )

 


  

