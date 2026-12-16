# villes= ["abidjan","yamoussoukro","bouake","bingerville"]
# for bouake in villes:
#  print(bouake) 



#  mot_de_passe = ""
#  while mot_de_passe != "python123":
#   mot_de_passe = input("mot de passe :")
# print("connexion reussie ")



nombre_mystere = 18
nombre_de_saisi = 0

while True:
    nombre_mystere_utilisateur = int(input("entrez le nombre mystere: "))
    nombre_de_saisi += 1

    if nombre_mystere_utilisateur > nombre_mystere:
        print("ce nombre est trop grand")
    elif nombre_mystere_utilisateur < nombre_mystere:
        print("ce nombre est trop petit")
    else:
        break

print("bravo! vous aviez trouvé le nombre mystere")
print("nombre de saisies :", nombre_de_saisi)


