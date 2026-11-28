import random

from flask import Flask, abort, render_template, request

from init_db import get_connection

app = Flask(__name__)

NB_QUESTIONS = 10


@app.route("/")
def accueil():
    with get_connection() as conn:
        matieres = conn.execute(
            "SELECT matiere, COUNT(*) FROM questions GROUP BY matiere ORDER BY matiere"
        ).fetchall()
    return render_template("index.html", matieres=matieres)


@app.route("/quiz/<matiere>")
def quiz(matiere):
    with get_connection() as conn:
        lignes = conn.execute(
            "SELECT id, enonce, choix FROM questions WHERE matiere = %s",
            (matiere,),
        ).fetchall()
    if not lignes:
        abort(404)
    random.shuffle(lignes)
    lignes = lignes[:NB_QUESTIONS]
    return render_template("quiz.html", matiere=matiere, questions=lignes)


@app.route("/resultat", methods=["POST"])
def resultat():
    matiere = request.form["matiere"]
    ids = [int(i) for i in request.form.getlist("ids")]

    with get_connection() as conn:
        lignes = conn.execute(
            "SELECT id, enonce, choix, bonne_reponse, explication "
            "FROM questions WHERE id = ANY(%s)",
            (ids,),
        ).fetchall()
        par_id = {ligne[0]: ligne for ligne in lignes}

        details = []
        score = 0
        for qid in ids:
            _, enonce, choix, bonne, explication = par_id[qid]
            reponse = request.form.get(f"q{qid}")
            choisie = int(reponse) if reponse is not None else None
            juste = choisie == bonne
            score += juste
            details.append({
                "enonce": enonce,
                "choix": choix,
                "bonne": bonne,
                "choisie": choisie,
                "juste": juste,
                "explication": explication,
            })

        conn.execute(
            "INSERT INTO scores (matiere, score, total) VALUES (%s, %s, %s)",
            (matiere, score, len(ids)),
        )

    return render_template(
        "resultat.html", matiere=matiere, score=score, total=len(ids), details=details
    )


if __name__ == "__main__":
    app.run(debug=True)