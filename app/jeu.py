import app.utils.utils as utils
from app.model.constantes import MESSAGES

def jouer_jeu():
    print(MESSAGES["bienvenue"])
    while True:
        joueur = utils.choix_joueur()
        if joueur == "quitter":
            print(MESSAGES["au_revoir"])
            break
        ordinateur = utils.choix_ordinateur()
        print(MESSAGES["choix_ordi"].format(ordinateur))
        
        resultat = utils.determiner_gagnant(joueur, ordinateur)
        
        if resultat == "egalite":
            print(MESSAGES["egalite"].format(joueur))
        elif resultat == "joueur":
            print(MESSAGES["victoire"].format(joueur, ordinateur))
        else:
            print(MESSAGES["defaite"].format(ordinateur, joueur))
        
        rejouer = input(MESSAGES["rejouer"]).strip().lower()
        if rejouer not in ["oui", "o"]:
            print(MESSAGES["au_revoir"])
            break