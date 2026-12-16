
nom=input("entre votre nom:")
age=int(input("entrer votre age:"))
print(f"bonjour{nom}, vous avez {age} ans ")



article = int(input("entrez le prix de l article en franc FCA :"))
quantite = float(input("entrez la quantite :"))
print(f"le total est: {article*quantite}")
tva = float(input("entrez la tva: "))
montant_tva = article*quantite*tva
print(f"votre montant_tva est:{montant_tva}")
montant_ttc = article*quantite+montant_tva
print(f"votre montant ttc est:{montant_ttc}")
print(f"bonjour {nom},votre montant TTC est{montant_ttc}")

total = int (input("entrez duree en seconde : "))
heure = total // 3600
minutes = (total % 3600)// 60
second = total % 60
print(f"{heure},{minutes},{second}")