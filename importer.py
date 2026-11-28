import json
import sys

from init_db import get_connection
from valider import valider_fichier


def importer(chemin):
    data, erreurs = valider_fichier(chemin)
    if erreurs:
        print("Fichier refusé :")
        for e in erreurs:
            print(" -", e)
        return

    ajoutees = 0
    with get_connection() as conn:
        for q in data["questions"]:
            cur = conn.execute(
                """
                INSERT INTO questions (matiere, enonce, choix, bonne_reponse, explication)
                VALUES (%s, %s, %s::jsonb, %s, %s)
                ON CONFLICT (matiere, enonce) DO NOTHING
                """,
                (data["matiere"], q["enonce"], json.dumps(q["choix"]),
                 q["bonne_reponse"], q["explication"]),
            )
            ajoutees += cur.rowcount

    print(f"{ajoutees} question(s) ajoutée(s) sur {len(data['questions'])}")


if __name__ == "__main__":
    importer(sys.argv[1])