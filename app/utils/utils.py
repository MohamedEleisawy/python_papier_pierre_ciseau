import random
from app.model.constantes import CHOIX, GAGNE_CONTRE, RACCOURCIS, MESSAGES

def simplifier_saisie() -> str:
    saisie = RACCOURCIS.strip().lower()
    return saisie


def choix_joueur() -> str:
    while True:
        saisie = input(MESSAGES["choix_joueur"]).strip().lower()
        for raccourcis, coup in RACCOURCIS.items():
            if saisie in raccourcis:
                return coup
        print("Choix invalide. Veuillez réessayer.")


def choix_ordinateur() -> str:
    return random.choice(CHOIX)


def determiner_gagnant(joueur: str, ordinateur: str) -> str:
    if joueur == ordinateur:
        return "egalite"
    if GAGNE_CONTRE[joueur] == ordinateur: 
        return "joueur"
    else:
        return "ordinateur"