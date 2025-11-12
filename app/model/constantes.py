CHOIX = ["pierre", "papier", "ciseau"]

GAGNE_CONTRE = { 
    "pierre": "ciseau",
    "papier": "pierre",
    "ciseau": "papier",
}

RACCOURCIS = {
    ("p", "pi", "pie", "pier","pierr", "pieri", "pieri", "pierre"): "pierre",
    ("pa", "pap", "papi", "papie", "papier"): "papier",
    ("c", "ci", "cis", "cisc", "cisca", "ciscau", "ciseau"): "ciseau", 
    ("q", "qu", "qui", "quit", "quitt", "quitte", "quitter"): "quitter",
}

MESSAGES = {
    "bienvenue": "Bienvenue👋 au jeu Pierre-Papier-Ciseau !🔥",
    "choix_joueur": "Veuillez choisir Pierre🪨, Papier📜 ou Ciseau✂️  (ou leurs raccourcis) : ",
    "choix_ordi": "L'ordinateur a choisi : {}",
    "egalite": "Égalité ! Vous et l'ordinateur avez choisi {}.😐",
    "victoire": "Félicitations ! {} bat {}. Vous avez gagné !🎊",
    "defaite": "Dommage ! {} bat {}. L'ordinateur a gagné !🥲",
    "rejouer": "Voulez-vous rejouer ? (oui/non) : ",
    "au_revoir": "Merci d'avoir joué ! À bientôt !👋",
}