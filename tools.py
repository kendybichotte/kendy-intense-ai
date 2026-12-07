
"""
TOOLS.PY
Outils métier de Kendy INTENSE AI.
Connecte les demandes des utilisateurs aux données d'INTENSE.
"""

from data_manager import (
    rechercher_cours,
    consulter_calendrier,
    verifier_prerequis,
    consulter_tarifs,
    rechercher_dans_documents
)


# ==========================================
# 1. RECHERCHE DE FORMATION
# ==========================================

def outil_rechercher_formation(nom_formation=None):
    """Recherche une formation dans les données d'INTENSE."""

    try:
        resultat = rechercher_cours(nom_formation)

        if not resultat:
            return "Aucune formation correspondante n'a été trouvée."

        return str(resultat)

    except Exception as erreur:
        return f"Erreur pendant la recherche de formation : {erreur}"


# ==========================================
# 2. CONSULTATION DU CALENDRIER
# ==========================================

def outil_consulter_calendrier(nom_formation=None):
    """Consulte le calendrier des formations."""

    try:
        resultat = consulter_calendrier(nom_formation)

        if not resultat:
            return "Aucune information de calendrier disponible."

        return str(resultat)

    except Exception as erreur:
        return f"Erreur pendant la consultation du calendrier : {erreur}"


# ==========================================
# 3. VERIFICATION DES PREREQUIS
# ==========================================

def outil_verifier_prerequis(nom_formation=None):
    """Recherche les prérequis d'une formation."""

    try:
        resultat = verifier_prerequis(nom_formation)

        if not resultat:
            return "Aucun prérequis précis n'a été trouvé dans les documents."

        return str(resultat)

    except Exception as erreur:
        return f"Erreur pendant la vérification des prérequis : {erreur}"


# ==========================================
# 4. CONSULTATION DES TARIFS
# ==========================================

def outil_consulter_tarifs(nom_formation=None):
    """Recherche les tarifs d'une formation."""

    try:
        resultat = consulter_tarifs(nom_formation)

        if not resultat:
            return "Aucun tarif correspondant n'a été trouvé."

        return str(resultat)

    except Exception as erreur:
        return f"Erreur pendant la consultation des tarifs : {erreur}"


# ==========================================
# 5. RECHERCHE DOCUMENTAIRE GENERALE
# ==========================================

def outil_rechercher_documents(question):
    """Recherche une réponse dans les documents officiels."""

    try:
        resultat = rechercher_dans_documents(question)

        if not resultat:
            return "Aucune information pertinente n'a été trouvée."

        return str(resultat)

    except Exception as erreur:
        return f"Erreur pendant la recherche documentaire : {erreur}"


# ==========================================
# 6. TEST DES OUTILS
# ==========================================

if __name__ == "__main__":

    print("=" * 45)
    print(" KENDY INTENSE AI - OUTILS METIER")
    print("=" * 45)

    outils = [
        ("Recherche de formation", outil_rechercher_formation),
        ("Consultation du calendrier", outil_consulter_calendrier),
        ("Vérification des prérequis", outil_verifier_prerequis),
        ("Consultation des tarifs", outil_consulter_tarifs),
        ("Recherche documentaire", outil_rechercher_documents)
    ]

    for nom, fonction in outils:
        print(f"\n{nom} : DISPONIBLE")
        print(f"Fonction : {fonction.__name__}")

    print("\nVérification terminée.")
