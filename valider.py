import json

CLES_FICHIER = {"matiere", "questions"}
CLES_QUESTION = {"enonce", "choix", "bonne_reponse", "explication"}


def valider_data(data):
    erreurs = []

    if not isinstance(data, dict) or set(data) != CLES_FICHIER:
        return [f"Le fichier doit avoir exactement les clés {sorted(CLES_FICHIER)}"]

    if not isinstance(data["matiere"], str) or not data["matiere"].strip():
        erreurs.append("matiere doit être un texte non vide")

    if not isinstance(data["questions"], list) or not data["questions"]:
        return erreurs + ["questions doit être une liste non vide"]

    for i, q in enumerate(data["questions"], start=1):
        if not isinstance(q, dict) or set(q) != CLES_QUESTION:
            erreurs.append(f"Question {i} : clés incorrectes")
            continue
        for cle in ("enonce", "explication"):
            if not isinstance(q[cle], str) or not q[cle].strip():
                erreurs.append(f"Question {i} : {cle} doit être un texte non vide")
        choix = q["choix"]
        if (not isinstance(choix, list) or len(choix) != 4
                or not all(isinstance(c, str) and c.strip() for c in choix)):
            erreurs.append(f"Question {i} : choix doit contenir 4 textes")
        elif len(set(choix)) != 4:
            erreurs.append(f"Question {i} : les 4 choix doivent être différents")
        br = q["bonne_reponse"]
        if type(br) is not int or not 0 <= br <= 3:
            erreurs.append(f"Question {i} : bonne_reponse doit être un entier de 0 à 3")

    return erreurs


def valider_fichier(chemin):
    with open(chemin, encoding="utf-8") as f:
        try:
            data = json.load(f)
        except json.JSONDecodeError as e:
            return None, [f"JSON invalide : {e}"]
    return data, valider_data(data)