
import csv
from pathlib import Path
from datetime import datetime
from threading import Lock


# ============================================================
# 1. CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent

LOGS_DIR = BASE_DIR / "logs"

FICHIER_LOGS = LOGS_DIR / "conversations.csv"

VERROU = Lock()

COLONNES = [
    "date_heure",
    "session_id",
    "evenement",
    "langue",
    "question",
    "reponse",
    "satisfaction",
    "details"
]


# ============================================================
# 2. INITIALISATION DU JOURNAL
# ============================================================

def initialiser_journal():

    try:

        LOGS_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        if not FICHIER_LOGS.exists():

            with open(
                FICHIER_LOGS,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as fichier:

                writer = csv.DictWriter(
                    fichier,
                    fieldnames=COLONNES
                )

                writer.writeheader()

        return True

    except Exception as erreur:

        print(
            "ERREUR - Initialisation du journal :",
            erreur
        )

        return False


# ============================================================
# 3. ENREGISTREMENT D'UN EVENEMENT
# ============================================================

def enregistrer_evenement(
    evenement,
    session_id="",
    langue="",
    question="",
    reponse="",
    satisfaction="",
    details=""
):

    try:

        ligne = {
            "date_heure": datetime.now().astimezone().isoformat(
                timespec="seconds"
            ),

            "session_id": session_id,
            "evenement": evenement,
            "langue": langue,
            "question": question,
            "reponse": reponse,
            "satisfaction": satisfaction,
            "details": details
        }

        with VERROU:

            # Vérifier l'initialisation
            if not initialiser_journal():
                return False

            # UTF-8 sans BOM supplémentaire à chaque ajout
            with open(
                FICHIER_LOGS,
                "a",
                newline="",
                encoding="utf-8"
            ) as fichier:

                writer = csv.DictWriter(
                    fichier,
                    fieldnames=COLONNES
                )

                writer.writerow(ligne)

        print(
            f"EVENEMENT ENREGISTRE : {evenement}"
        )

        print(
            f"Fichier : {FICHIER_LOGS}"
        )

        return True

    except Exception as erreur:

        print(
            "ERREUR - Enregistrement :",
            erreur
        )

        return False


# ============================================================
# 4. ENREGISTREMENT D'UNE CONVERSATION
# ============================================================

def enregistrer_conversation(
    question,
    reponse,
    langue="inconnue",
    session_id=""
):

    return enregistrer_evenement(

        evenement="conversation",

        session_id=session_id,

        langue=langue,

        question=question,

        reponse=reponse
    )


# ============================================================
# 5. ENREGISTREMENT DE LA SATISFACTION
# ============================================================

def enregistrer_satisfaction(
    satisfaction,
    question="",
    langue="",
    session_id=""
):

    valeurs_autorisees = [
        "satisfait",
        "non_satisfait"
    ]

    if satisfaction not in valeurs_autorisees:

        print(
            "ERREUR : valeur de satisfaction invalide :",
            satisfaction
        )

        return False

    if not question or not question.strip():

        print(
            "ERREUR : aucune question associée à cet avis."
        )

        return False

    return enregistrer_evenement(

        evenement="satisfaction",

        session_id=session_id,

        langue=langue,

        question=question,

        satisfaction=satisfaction
    )


# ============================================================
# 6. ENREGISTREMENT DES ERREURS
# ============================================================

def enregistrer_erreur(
    erreur,
    contexte="",
    session_id=""
):

    return enregistrer_evenement(

        evenement="erreur",

        session_id=session_id,

        details=str(erreur),

        question=contexte
    )


# ============================================================
# 7. TEST DU SYSTEME DE JOURNALISATION
# ============================================================

def tester_journalisation():

    print("=" * 55)
    print("KENDY INTENSE AI - TEST DE JOURNALISATION")
    print("=" * 55)

    if not initialiser_journal():

        print("Échec de l'initialisation.")

        return False

    print("Initialisation : OK")

    resultat = enregistrer_satisfaction(

        satisfaction="satisfait",

        question="Test du système de satisfaction",

        langue="fr",

        session_id="TEST-KENDY-001"
    )

    if resultat:

        print("\nTest d'enregistrement : REUSSI")

        print("Fichier :", FICHIER_LOGS)

        print("\nVérifiez le fichier CSV.")

        return True

    print("\nTest d'enregistrement : ECHEC")

    return False


# ============================================================
# 8. EXECUTION DIRECTE
# ============================================================

if __name__ == "__main__":

    tester_journalisation()
