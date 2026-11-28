# TEST ME

Application web de révision en QCM pour les cours ASRBD (EPSI B3).

## Problème résolu
Étudiant en reconversion vers l'administration systèmes et réseaux, j'ai besoin
d'un outil simple pour réviser mes cours sous forme de QCM, avec correction
et explication.

## Fonctionnalités
- Choix d'une matière.
- Quiz de questions à choix multiples (4 choix, 1 bonne réponse).
- Score, corrections et explications à la fin.
- Historique des scores enregistré dans PostgreSQL.
- Import de questions depuis un fichier JSON validé.
- Matières disponibles : Active Directory, Ansible, Networking, Sauvegarde, Supervision.

## Architecture
| Brique | Technologie | Rôle |
|---|---|---|
| Interface | HTML (Jinja2) | Pages du quiz |
| Logique | Python + Flask | Routes, correction, score |
| Données | PostgreSQL + psycopg | Tables `questions` et `scores` |
| Import | `valider.py` + `importer.py` | Contrôle du JSON puis insertion |

## Installation
1. Créer et activer un venv, puis `pip install -r requirements.txt`.
2. Créer la base `testme` et l'utilisateur dans PostgreSQL.
3. Copier `.env.example` en `.env` et mettre le mot de passe.
4. Créer les tables : `python init_db.py`.
5. Importer des questions : `python importer.py data/exemple.json`.
6. Lancer l'application : `python app.py`, puis ouvrir http://127.0.0.1:5000.

## Format du JSON
Voir `data/exemple.json`. Chaque question a : `enonce`, `choix` (4 textes),
`bonne_reponse` (entier de 0 à 3), `explication`.

## Génération des questions
Les questions sont générées avec un outil d'IA à partir des cours, puis
relues et validées par `valider.py` avant l'import.

## Évolutions possibles
Niveaux de difficulté, rappels quotidiens, comptes utilisateurs.