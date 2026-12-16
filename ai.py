import random

# Base de connaissances de notre IA
reponses = {
    "bonjour": [
        "Bonjour ! Comment vas-tu ?",
        "Salut ! Que puis-je faire pour toi ?"
    ],
    "comment tu vas": [
        "Je vais très bien, merci !",
        "Tout va bien de mon côté !"
    ],
    "ton nom": [
        "Je suis MiniIA, ton assistant intelligent."
    ],
    "python": [
        "Python est un langage de programmation très puissant."
    ],
    "merci": [
        "Avec plaisir !",
        "Je suis là pour t'aider."
    ]
}

print("MiniIA : Bonjour ! Je suis ton assistant.")

while True:
    question = input("\nToi : ").lower()

    if question == "quitter":
        print("MiniIA : À bientôt !")
        break

    trouve = False

    for mot_cle, liste_reponses in reponses.items():
        if mot_cle in question:
            print("MiniIA :", random.choice(liste_reponses))
            trouve = True
            break

    if not trouve:
        print("MiniIA : Je ne connais pas encore cette réponse.")