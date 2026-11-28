import os

import psycopg
from dotenv import load_dotenv

load_dotenv()

SCHEMA = """
CREATE TABLE IF NOT EXISTS questions (
    id SERIAL PRIMARY KEY,
    matiere TEXT NOT NULL,
    enonce TEXT NOT NULL,
    choix JSONB NOT NULL,
    bonne_reponse SMALLINT NOT NULL CHECK (bonne_reponse BETWEEN 0 AND 3),
    explication TEXT NOT NULL,
    UNIQUE (matiere, enonce)
);

CREATE TABLE IF NOT EXISTS scores (
    id SERIAL PRIMARY KEY,
    matiere TEXT NOT NULL,
    score INTEGER NOT NULL,
    total INTEGER NOT NULL,
    date_quiz TIMESTAMP NOT NULL DEFAULT NOW()
);
"""


def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
    )


if __name__ == "__main__":
    with get_connection() as conn:
        conn.execute(SCHEMA)
    print("Tables créées")