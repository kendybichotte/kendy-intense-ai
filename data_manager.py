
import re
import unicodedata
from pathlib import Path
from functools import lru_cache

from openpyxl import load_workbook
from docx import Document
from pypdf import PdfReader


# ==========================================================
# 1. CONFIGURATION DES CHEMINS
# ==========================================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"

FORMATIONS_PATH = DATA_DIR / "formations.xlsx"
PLANNING_PATH = DATA_DIR / "planning.xlsx"
REGLEMENTS_PATH = DATA_DIR / "reglements.docx"
SYLLABUS_PATH = DATA_DIR / "syllabus.pdf"


# ==========================================================
# 2. OUTILS DE NORMALISATION
# ==========================================================

def normaliser_texte(texte):
    """Supprime les accents et uniformise un texte."""

    if texte is None:
        return ""

    texte = str(texte).lower().strip()

    texte = unicodedata.normalize("NFD", texte)
    texte = "".join(
        caractere
        for caractere in texte
        if unicodedata.category(caractere) != "Mn"
    )

    return re.sub(r"\s+", " ", texte)


def formater_montant(montant):
    """Formate un montant en gourdes haïtiennes."""

    try:
        montant = float(montant)

        if montant.is_integer():
            montant = int(montant)

        return f"{montant:,}".replace(",", " ") + " HTG"

    except (ValueError, TypeError):
        return str(montant)


# ==========================================================
# 3. VÉRIFICATION DES FICHIERS
# ==========================================================

def verifier_fichiers():
    """Vérifie la présence des documents de l'institution."""

    fichiers = {
        "Formations et tarifs": FORMATIONS_PATH,
        "Planning": PLANNING_PATH,
        "Règlements": REGLEMENTS_PATH,
        "Syllabus": SYLLABUS_PATH
    }

    resultats = {}

    for nom, chemin in fichiers.items():
        resultats[nom] = chemin.is_file()

    return resultats


# ==========================================================
# 4. LECTURE DES DOCUMENTS
# ==========================================================

@lru_cache(maxsize=1)
def _lire_reglement_cache(modification):
    """Lit le règlement et conserve le résultat en mémoire."""

    if not REGLEMENTS_PATH.is_file():
        return ""

    document = Document(REGLEMENTS_PATH)

    textes = []

    for paragraphe in document.paragraphs:
        if paragraphe.text.strip():
            textes.append(paragraphe.text.strip())

    for tableau in document.tables:
        for ligne in tableau.rows:
            cellules = [
                cellule.text.strip()
                for cellule in ligne.cells
                if cellule.text.strip()
            ]

            if cellules:
                textes.append(" | ".join(cellules))

    return "\n".join(textes)


def lire_reglement():
    if not REGLEMENTS_PATH.is_file():
        return "Le fichier des règlements est introuvable."

    return _lire_reglement_cache(REGLEMENTS_PATH.stat().st_mtime_ns)


@lru_cache(maxsize=1)
def _lire_syllabus_cache(modification):
    """Lit le syllabus PDF et conserve son contenu en mémoire."""

    if not SYLLABUS_PATH.is_file():
        return ""

    lecteur = PdfReader(str(SYLLABUS_PATH))

    textes = []

    for page in lecteur.pages:
        texte = page.extract_text()

        if texte:
            textes.append(texte.strip())

    return "\n".join(textes)


def lire_syllabus():
    if not SYLLABUS_PATH.is_file():
        return "Le fichier du syllabus est introuvable."

    return _lire_syllabus_cache(SYLLABUS_PATH.stat().st_mtime_ns)


# ==========================================================
# 5. LECTURE DU PLANNING EXCEL
# ==========================================================

@lru_cache(maxsize=1)
def _lire_planning_cache(modification):
    """Charge le planning Excel une seule fois par version du fichier."""

    if not PLANNING_PATH.is_file():
        return []

    classeur = load_workbook(
        PLANNING_PATH,
        read_only=True,
        data_only=True
    )

    resultats = []

    for feuille in classeur.worksheets:
        resultats.append(f"\nFEUILLE : {feuille.title}")

        for ligne in feuille.iter_rows(values_only=True):
            valeurs = [
                str(valeur).strip()
                for valeur in ligne
                if valeur is not None
            ]

            if valeurs:
                resultats.append(" | ".join(valeurs))

    classeur.close()

    return resultats


def lire_planning():
    if not PLANNING_PATH.is_file():
        return "Le fichier du planning est introuvable."

    contenu = _lire_planning_cache(
        PLANNING_PATH.stat().st_mtime_ns
    )

    return "\n".join(contenu)


# ==========================================================
# 6. LECTURE DES FORMATIONS ET DES TARIFS
# ==========================================================

@lru_cache(maxsize=1)
def _charger_formations_cache(modification):
    """Charge les formations et les tarifs depuis Excel."""

    if not FORMATIONS_PATH.is_file():
        return []

    classeur = load_workbook(
        FORMATIONS_PATH,
        read_only=True,
        data_only=True
    )

    if "Formations" not in classeur.sheetnames:
        classeur.close()
        raise ValueError(
            "La feuille 'Formations' est absente du fichier formations.xlsx."
        )

    feuille = classeur["Formations"]

    lignes = feuille.iter_rows(values_only=True)

    entetes = next(lignes, None)

    if not entetes:
        classeur.close()
        return []

    entetes_normalisees = [
    re.sub(
        r"[^a-z0-9]+",
        " ",
        normaliser_texte(entete)
    ).strip()
    for entete in entetes
]

    colonnes_requises = [
        "formation",
        "prix htg",
        "frais inscription htg",
        "duree"
    ]

    for colonne in colonnes_requises:
        if colonne not in entetes_normalisees:
            classeur.close()
            raise ValueError(
                f"La colonne '{colonne}' est absente du fichier Excel."
            )

    index_formation = entetes_normalisees.index("formation")
    index_prix = entetes_normalisees.index("prix htg")
    index_frais = entetes_normalisees.index("frais inscription htg")
    index_duree = entetes_normalisees.index("duree")

    formations = []

    for ligne in lignes:

        if not ligne or len(ligne) <= max(
            index_formation,
            index_prix,
            index_frais,
            index_duree
        ):
            continue

        nom = ligne[index_formation]

        if not nom:
            continue

        formations.append({
            "formation": str(nom).strip(),
            "prix": ligne[index_prix],
            "frais": ligne[index_frais],
            "duree": ligne[index_duree]
        })

    classeur.close()

    return formations


def lire_formations():
    """Retourne la liste des formations enregistrées."""

    if not FORMATIONS_PATH.is_file():
        return []

    return _charger_formations_cache(
        FORMATIONS_PATH.stat().st_mtime_ns
    )


def consulter_tarifs(question=""):
    """Recherche les tarifs correspondant à une question."""

    formations = lire_formations()

    if not formations:
        return "Aucune information tarifaire n'est disponible."

    question_normalisee = normaliser_texte(question)

    resultats = []

    for formation in formations:

        nom = formation["formation"]
        nom_normalise = normaliser_texte(nom)

        # Si une question précise est posée,
        # on privilégie les formations correspondantes.
        if question_normalisee:
            mots = [
                mot for mot in nom_normalise.split()
                if len(mot) > 2
            ]

            correspondance = any(
                mot in question_normalisee
                for mot in mots
            )

            if not correspondance:
                continue

        resultat = (
            f"Formation : {nom}\n"
            f"Prix : {formater_montant(formation['prix'])}\n"
            f"Frais d'inscription : "
            f"{formater_montant(formation['frais'])}\n"
            f"Durée : {formation['duree']}\n"
        )

        resultats.append(resultat)

    if not resultats:
        return (
            "Aucun tarif précis ne correspond à cette question. "
            "Voici les tarifs disponibles :\n\n"
            + consulter_tarifs()
        )

    return "\n".join(resultats)


# ==========================================================
# 7. CHARGEMENT GLOBAL DES DOCUMENTS
# ==========================================================

def charger_documents():
    """Rassemble les informations des différentes sources."""

    documents = {}

    documents["reglements"] = lire_reglement()
    documents["planning"] = lire_planning()
    documents["syllabus"] = lire_syllabus()
    documents["formations"] = consulter_tarifs()

    return documents


# ==========================================================
# 8. RECHERCHE DANS LES DOCUMENTS
# ==========================================================



def rechercher_dans_documents(question):
    """
    Recherche documentaire améliorée avec détection de l'intention,
    synonymes et priorité aux documents les plus pertinents.
    """

    documents = charger_documents()
    question_normalisee = normaliser_texte(question)

    if not question_normalisee:
        return "Veuillez poser une question."

    mots = set(question_normalisee.split())

    # Détection des intentions
    intentions = {
        "formations": {
            "formation", "formations", "cours", "programme",
            "programmes", "apprendre", "propose", "offre",
            "offrir", "disponible"
        },
        "tarifs": {
            "prix", "tarif", "tarifs", "coute", "cout",
            "combien", "payer", "paiement", "montant", "frais"
        },
        "planning": {
            "quand", "commence", "commencent", "debut",
            "date", "horaire", "horaires", "planning",
            "calendrier", "heure", "cours"
        },
        "reglements": {
            "regle", "regles", "reglement", "discipline",
            "interdit", "obligation", "absence", "retard",
            "comportement"
        },
        "prerequis": {
            "prerequis", "condition", "conditions",
            "niveau", "connaissance", "experience"
        }
    }

    intentions_detectees = []

    for intention, mots_cles in intentions.items():
        if mots.intersection(mots_cles):
            intentions_detectees.append(intention)

    # Synonymes pour élargir la recherche
    synonymes = {
        "formation": ["cours", "apprentissage", "programme"],
        "prix": ["tarif", "cout", "montant", "paiement"],
        "inscription": ["admission", "inscrire", "enregistrer"],
        "planning": ["calendrier", "horaire", "date", "seance"],
        "debut": ["commence", "commencent", "demarrage"],
        "reglement": ["regle", "discipline", "obligation"],
        "prerequis": ["condition", "niveau", "experience"]
    }

    mots_recherche = set(mots)

    for mot, variantes in synonymes.items():
        if mot in mots:
            mots_recherche.update(variante for variante in variantes)

        if any(variante in mots for variante in variantes):
            mots_recherche.add(mot)

    resultats = []

    for nom_document, contenu in documents.items():

        if not contenu:
            continue

        if isinstance(contenu, list):
            contenu = "\n".join(str(element) for element in contenu)

        lignes = str(contenu).splitlines()

        for ligne in lignes:

            ligne_normalisee = normaliser_texte(ligne)

            if not ligne_normalisee:
                continue

            mots_ligne = set(ligne_normalisee.split())

            score = 0

            # Correspondance des mots
            for mot in mots_recherche:
                if len(mot) > 2 and mot in mots_ligne:
                    score += 1

            # Priorité selon l'intention détectée
            if "formations" in intentions_detectees:
                if nom_document == "formations":
                    score += 10

            if "tarifs" in intentions_detectees:
                if nom_document == "formations":
                    score += 15
                elif nom_document == "reglements":
                    score -= 2

            if "planning" in intentions_detectees:
                if nom_document == "planning":
                    score += 15

            if "reglements" in intentions_detectees:
                if nom_document == "reglements":
                    score += 12

            if "prerequis" in intentions_detectees:
                if nom_document == "syllabus":
                    score += 15

            # Bonus pour les termes particulièrement pertinents
            if nom_document == "planning":
                if any(mot in ligne_normalisee for mot in [
                    "date", "debut", "seance", "formation"
                ]):
                    if "planning" in intentions_detectees:
                        score += 3

            if nom_document == "formations":
                if "formation :" in ligne_normalisee:
                    if "formations" in intentions_detectees:
                        score += 4

                if "prix :" in ligne_normalisee:
                    if "tarifs" in intentions_detectees:
                        score += 4

            if score > 0:
                resultats.append({
                    "document": nom_document,
                    "score": score,
                    "contenu": ligne.strip()
                })

    if not resultats:
        return (
            "Aucune information pertinente n'a été trouvée "
            "dans les documents disponibles."
        )

    # Classement par pertinence
    resultats.sort(
        key=lambda element: element["score"],
        reverse=True
    )

    passages = []
    deja_vus = set()

    # Nombre de résultats adapté au type de question
    limite = 15 if "planning" in intentions_detectees else 12

    for resultat in resultats:

        contenu = resultat["contenu"]
        cle = (resultat["document"], contenu)

        if cle in deja_vus:
            continue

        deja_vus.add(cle)

        passages.append(
            f"[Source : {resultat['document']}]\n"
            f"{contenu}"
        )

        if len(passages) >= limite:
            break

    return "\n\n".join(passages)

# ==========================================================
# 9. RECHERCHE D'UNE FORMATION
# ==========================================================

def rechercher_cours(question):
    """Recherche une formation dans les données disponibles."""

    formations = lire_formations()

    question_normalisee = normaliser_texte(question)

    resultats = []

    for formation in formations:

        nom = formation["formation"]
        nom_normalise = normaliser_texte(nom)

        mots = [
            mot for mot in nom_normalise.split()
            if len(mot) > 2
        ]

        if any(mot in question_normalisee for mot in mots):

            resultats.append(
                f"Formation : {nom}\n"
                f"Prix : {formater_montant(formation['prix'])}\n"
                f"Durée : {formation['duree']}"
            )

    if resultats:
        return "\n\n".join(resultats)

    return "Aucune formation correspondante n'a été trouvée."


# ==========================================================
# 10. CONSULTATION DU CALENDRIER
# ==========================================================

def consulter_calendrier():
    """Retourne les informations du planning."""

    return lire_planning()


# ==========================================================
# 11. VÉRIFICATION DES PRÉREQUIS
# ==========================================================

def verifier_prerequis(question=""):
    """Recherche les prérequis dans le syllabus."""

    syllabus = lire_syllabus()

    if not syllabus or "introuvable" in syllabus.lower():
        return "Les informations sur les prérequis sont indisponibles."

    if not question:
        return syllabus

    question_normalisee = normaliser_texte(question)

    lignes = syllabus.splitlines()

    resultats = []

    mots_question = [
        mot for mot in question_normalisee.split()
        if len(mot) > 2
    ]

    mots_cles = [
        "prerequis",
        "condition",
        "niveau",
        "connaissance",
        "exigence"
    ]

    for index, ligne in enumerate(lignes):

        ligne_normalisee = normaliser_texte(ligne)

        if any(mot in ligne_normalisee for mot in mots_cles):
            resultats.append(ligne.strip())

        elif any(
            mot in ligne_normalisee
            for mot in mots_question
        ):
            resultats.append(ligne.strip())

    if resultats:
        return "\n".join(resultats[:15])

    return (
        "Aucune information précise sur les prérequis "
        "n'a été trouvée dans le syllabus."
    )


# ==========================================================
# 12. TEST DU GESTIONNAIRE DE DONNÉES
# ==========================================================

if __name__ == "__main__":

    print("\n====================================")
    print(" KENDY INTENSE AI - DATA MANAGER")
    print("====================================\n")

    print("Vérification des fichiers :\n")

    fichiers = verifier_fichiers()

    for nom, existe in fichiers.items():
        statut = "DISPONIBLE" if existe else "INTROUVABLE"
        print(f"{nom} : {statut}")

    print("\nFormations et tarifs :\n")
    print(consulter_tarifs())

    print("\nTest de recherche documentaire :\n")
    print(rechercher_dans_documents("formations et inscriptions"))

    print("\nGestionnaire de données prêt.")
