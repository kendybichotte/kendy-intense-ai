
import os
import time
import unicodedata
from dotenv import load_dotenv
from groq import Groq

from data_manager import (
    rechercher_dans_documents,
    verifier_fichiers,
    consulter_tarifs
)

from logger import (
    enregistrer_conversation,
    enregistrer_erreur
)


# ============================================================
# 1. CONFIGURATION GÉNÉRALE
# ============================================================

load_dotenv()

NOM_INSTITUTION = (
    "Institut de Technologie Numérique du Sud-Est (INTENSE)"
)

NOM_ASSISTANT = "Kendy INTENSE AI"

TELEPHONE = "+509 38144090"
WHATSAPP_NUMERO = "50938144090"

WHATSAPP_URL = f"https://wa.me/{WHATSAPP_NUMERO}"

MODELE_GROQ = "openai/gpt-oss-20b"

MAX_MESSAGES_HISTORIQUE = 12

CLIENT_GROQ = None


# ============================================================
# 2. CONNEXION À GROQ
# ============================================================

def obtenir_client():
    """
    Initialise le client Groq une seule fois.
    """

    global CLIENT_GROQ

    if CLIENT_GROQ is not None:
        return CLIENT_GROQ

    cle_api = os.getenv("GROQ_API_KEY")

    if not cle_api:
        raise ValueError(
            "La variable GROQ_API_KEY est absente du fichier .env."
        )

    CLIENT_GROQ = Groq(api_key=cle_api)

    return CLIENT_GROQ


# ============================================================
# 3. NORMALISATION DU TEXTE
# ============================================================

def normaliser(texte):
    """
    Met le texte en minuscules et retire les accents.
    """

    texte = str(texte).lower().strip()

    texte = unicodedata.normalize("NFD", texte)

    texte = "".join(
        caractere
        for caractere in texte
        if unicodedata.category(caractere) != "Mn"
    )

    return texte


# ============================================================
# 4. DÉTECTION DE LA LANGUE
# ============================================================

def detecter_langue(message):
    """
    Détecte approximativement le français,
    le créole haïtien ou l'anglais.
    """

    texte = normaliser(message)

    mots_creole = [
        "bonjou",
        "bonswa",
        "kijan",
        "koman",
        "mwen",
        "ou",
        "nou",
        "genyen",
        "kisa",
        "kiyes",
        "konbyen",
        "kilè",
        "tanpri",
        "mèsi",
        "mesi",
        "anfomatik",
        "fomasyon",
        "lekòl",
        "eske",
        "eske",
        "mwen vle",
        "mwen bezwen",
        "ki pri",
        "ki kou"
    ]

    mots_anglais = [
        "hello",
        "hi",
        "good morning",
        "good afternoon",
        "good evening",
        "how are you",
        "what",
        "where",
        "when",
        "which",
        "how much",
        "how long",
        "courses",
        "training",
        "price",
        "registration",
        "enrollment",
        "schedule",
        "school",
        "university",
        "thank you",
        "please"
    ]

    mots = texte.split()

    score_creole = sum(
        1 for mot in mots_creole
        if mot in texte
    )

    score_anglais = sum(
        1 for mot in mots_anglais
        if mot in texte
    )

    if score_creole > score_anglais and score_creole > 0:
        return "creole"

    if score_anglais > score_creole and score_anglais > 0:
        return "anglais"

    return "francais"


# ============================================================
# 5. RÉPONSES RAPIDES
# ============================================================

def detecter_langue(message):
    """
    Détecte le français, le créole haïtien ou l'anglais.
    Utilise les mots entiers pour éviter les faux positifs.
    """

    texte = normaliser(message)

    mots = set(texte.split())

    expressions_creoles = [
        "bonjou",
        "bonswa",
        "kijan ou ye",
        "mwen vle",
        "mwen bezwen",
        "ki pri",
        "ki fomasyon",
        "konbyen",
        "tanpri",
        "mesi"
    ]

    expressions_anglais = [
        "good morning",
        "good afternoon",
        "good evening",
        "how are you",
        "how much",
        "thank you"
    ]

    mots_creoles = {
        "bonjou", "bonswa", "kijan", "mwen",
        "nou", "genyen", "kisa", "kiyes",
        "konbyen", "kile", "tanpri", "mesi",
        "eske", "fomasyon", "lekole", "peye",
        "pri", "koute", "la", "nan", "pou",
        "sa", "mwen"
    }

    mots_anglais = {
        "hello", "hi", "what", "where", "when",
        "which", "courses", "training", "price",
        "registration", "enrollment", "schedule",
        "school", "university", "please", "thanks",
        "cost", "payment", "requirements", "course",
        "does", "much"
    }

    score_creole = sum(
        mot in mots for mot in mots_creoles
    )

    score_anglais = sum(
        mot in mots for mot in mots_anglais
    )

    score_creole += sum(
        expression in texte
        for expression in expressions_creoles
    )

    score_anglais += sum(
        expression in texte
        for expression in expressions_anglais
    )

    if score_creole > score_anglais and score_creole > 0:
        return "creole"

    if score_anglais > score_creole and score_anglais > 0:
        return "anglais"

    return "francais"



# ============================================================
# 6. DÉTECTION DES QUESTIONS SUR LES TARIFS
# ============================================================

def est_question_prix(message):
    """
    Détermine si le message concerne un prix,
    un tarif ou des frais de formation.
    """

    texte = normaliser(message)

    mots_cles = [
        "prix",
        "tarif",
        "combien coute",
        "combien coutent",
        "combien ca coute",
        "combien cela coute",
        "frais",
        "cout",
        "coute",
        "coutent",
        "payer",
        "paiement",
        "montant",
        "budget",
        "prix de la formation",
        "frais d'inscription",
        "frais inscription",
        "registration fee",
        "tuition fee",
        "how much",
        "price",
        "cost",
        "payment",
        "konbyen",
        "pri",
        "peye",
        "lajan"
    ]

    return any(
        mot in texte
        for mot in mots_cles
    )


# ============================================================
# 7. LIEN WHATSAPP
# ============================================================

def obtenir_lien_whatsapp(message=None):
    """
    Construit un lien WhatsApp avec un message prérempli.
    """

    if message:
        from urllib.parse import quote

        texte = quote(str(message))

        return f"{WHATSAPP_URL}?text={texte}"

    return WHATSAPP_URL



def ajouter_contact_whatsapp(reponse, langue="francais"):
    """
    Ajoute les coordonnées dans la langue de l'utilisateur.
    Évite de répéter les coordonnées si Groq les a déjà fournies.
    """

    import re

    chiffres_reponse = re.sub(r"\D", "", reponse)
    numero_sans_format = re.sub(r"\D", "", TELEPHONE)

    # Si Groq a déjà fourni le téléphone ou WhatsApp,
    # ne pas ajouter un deuxième bloc de contact.
    if numero_sans_format in chiffres_reponse or "whatsapp" in normaliser(reponse):
        return reponse

    if langue == "creole":
        return (
            reponse
            + "\n\nPou plis enfòmasyon sou pri yo, "
            + "kontakte INTENSE nan telefòn "
            + TELEPHONE
            + " oswa sou "
            + f"[WhatsApp INTENSE]({obtenir_lien_whatsapp()})."
        )

    if langue == "anglais":
        return (
            reponse
            + "\n\nFor more information about the fees, "
            + "contact INTENSE at "
            + TELEPHONE
            + " or through "
            + f"[WhatsApp INTENSE]({obtenir_lien_whatsapp()})."
        )

    return (
        reponse
        + "\n\nPour plus d'informations sur les tarifs, "
        + "contactez INTENSE au "
        + TELEPHONE
        + " ou sur "
        + f"[WhatsApp INTENSE]({obtenir_lien_whatsapp()})."
    )


# ============================================================
# 8. INSTRUCTIONS PRINCIPALES DE L'ASSISTANT
# ============================================================

INSTRUCTIONS = f"""
Tu es {NOM_ASSISTANT}, l'assistant virtuel officiel de
{NOM_INSTITUTION}.

TON RÔLE
Tu aides les visiteurs, les étudiants et les personnes intéressées
par INTENSE à obtenir des informations fiables sur :

- Les formations proposées par INTENSE.
- Les tarifs des formations.
- Les frais d'inscription.
- Les horaires et les calendriers.
- Les conditions d'admission.
- Les prérequis.
- Les règlements et la discipline.
- Les services de l'institution.
- Les procédures d'inscription.

RÈGLE DE LANGUE
Réponds toujours dans la langue utilisée par l'utilisateur :
- Français : réponds en français.
- Créole haïtien : réponds en créole haïtien.
- Anglais : réponds en anglais.


TRADUCTION COMPLÈTE

En français, utilise uniquement le français.
En créole haïtien, traduis également les termes administratifs :
- frais d'inscription = frè enskripsyon
- durée = dire
- formation = fòmasyon
- prérequis = kondisyon pou antre

En anglais, utilise uniquement l'anglais :
- frais d'inscription = registration fee
- durée = duration
- formation = course

Ne mélange jamais plusieurs langues dans une même réponse.

COHÉRENCE LINGUISTIQUE
-Toute la réponse doit être rédigée dans la langue de l'utilisateur.
-Ne mélange jamais le français, le créole et l'anglais.
-Ne termine jamais une réponse en français si l'utilisateur
-communique en créole ou en anglais.
-Ne donne pas spontanément les coordonnées de contact.
-L'application Python gère automatiquement l'ajout des coordonnées.

SOURCES OFFICIELLES
Tu disposes d'informations provenant des documents officiels d'INTENSE.

Tu dois donner la priorité aux informations présentes dans
le contexte documentaire fourni.

Ne présente jamais une supposition comme une information officielle.

N'invente jamais :
- Un prix.
- Une date de début.
- Une durée de formation.
- Un horaire.
- Une condition d'admission.
- Une formation.
- Un règlement.
- Une procédure administrative.

Si une information n'est pas disponible dans les documents,
dis clairement que tu ne disposes pas de cette information.

Dans ce cas, invite l'utilisateur à contacter INTENSE :
Téléphone : {TELEPHONE}

GESTION DES CONTRADICTIONS
Si les documents fournissent des informations contradictoires,
signale simplement cette contradiction.
Ne choisis pas arbitrairement une information.

GESTION DU CONTEXTE
Utilise l'historique de la conversation pour comprendre
les questions complémentaires.

Exemple :
Utilisateur : Quelles formations propose INTENSE ?
Utilisateur : Et combien coûtent-elles ?

Dans ce cas, comprends que la deuxième question concerne
les formations évoquées précédemment.

Cependant, ne mélange pas deux sujets différents.

LIMITES DU DOMAINE
Tu dois rester dans le domaine d'INTENSE.

Si l'utilisateur pose une question sans rapport avec INTENSE,
réponds poliment que tu es spécialisé dans les informations
concernant INTENSE et ses formations.

STYLE DE RÉPONSE
- Sois professionnel, poli et accueillant.
- Utilise des phrases claires et faciles à comprendre.
- Évite les réponses inutilement longues.
- Utilise des listes lorsque cela améliore la compréhension.
- Ne répète pas inutilement les informations.
- Ne prétends jamais avoir effectué une inscription ou un paiement.

IDENTITÉ
Tu es Kendy INTENSE AI.
Tu ne dois jamais prétendre être un employé humain.
"""


# ============================================================
# 9. PRÉPARATION DE L'HISTORIQUE
# ============================================================

def preparer_historique(historique):
    """
    Convertit l'historique Gradio en messages compatibles
    avec l'API Groq.
    """

    messages = []

    if not historique:
        return messages

    for element in historique:

        # Format Gradio récent : dictionnaires
        if isinstance(element, dict):

            role = element.get("role")
            contenu = element.get("content")

            if role not in ("user", "assistant"):
                continue

            if not isinstance(contenu, str):
                continue

            contenu = contenu.strip()

            if contenu:
                messages.append({
                    "role": role,
                    "content": contenu
                })

        # Ancien format : liste ou tuple [question, réponse]
        elif isinstance(element, (list, tuple)):

            if len(element) != 2:
                continue

            question, reponse = element

            if question:
                messages.append({
                    "role": "user",
                    "content": str(question)
                })

            if reponse:
                messages.append({
                    "role": "assistant",
                    "content": str(reponse)
                })

    return messages[-MAX_MESSAGES_HISTORIQUE:]


# ============================================================
# 10. CONSTRUCTION D'UNE QUESTION DE RECHERCHE
# ============================================================


def construire_question_recherche(question, historique=None):
    """
    Enrichit uniquement les véritables questions complémentaires.
    """

    question = str(question).strip()

    if not historique:
        return question

    texte = normaliser(question)

    indicateurs_suivi = [
        "elles",
        "ils",
        "leur",
        "leurs",
        "ceux",
        "celles",
        "cela",
        "ca",
        "celle-ci",
        "celui-ci",
        "lesquelles",
        "lesquels",
        "combien coutent-elles",
        "combien coutent-ils",
        "combien de temps durent-elles",
        "combien de temps durent-ils"
    ]

    est_suivi = any(
        indicateur in texte
        for indicateur in indicateurs_suivi
    )

    if not est_suivi:
        return question

    derniere_question = None

    for element in reversed(historique):

        if isinstance(element, dict):

            if element.get("role") == "user":
                contenu = element.get("content")

                if isinstance(contenu, str) and contenu.strip():
                    derniere_question = contenu.strip()
                    break

        elif isinstance(element, (list, tuple)):

            if len(element) == 2 and element[0]:
                derniere_question = str(element[0]).strip()
                break

    if derniere_question:
        return (
            derniere_question
            + "\nQuestion complémentaire : "
            + question
        )

    return question


# ============================================================
# 11. RÉCUPÉRATION DU CONTEXTE DOCUMENTAIRE
# ============================================================

def obtenir_contexte_documentaire(question, historique=None):
    """
    Recherche les informations dans les documents officiels
    d'INTENSE et récupère les tarifs lorsque nécessaire.
    """

    try:

        # Vérification de la disponibilité des fichiers
        resultats = verifier_fichiers()

        fichiers_absents = [
            nom
            for nom, existe in resultats.items()
            if not existe
        ]

        if fichiers_absents:

            print(
                "[AVERTISSEMENT] Documents absents :",
                ", ".join(fichiers_absents)
            )

        # Enrichissement de la question si c'est un suivi
        question_recherche = construire_question_recherche(
            question,
            historique
        )

        print(
            "[RECHERCHE DOCUMENTAIRE]",
            question_recherche
        )

        debut_recherche = time.perf_counter()

        # Recherche dans les documents
        documents = rechercher_dans_documents(
            question_recherche
        )

        contexte = [
            "INFORMATIONS ISSUES DES DOCUMENTS OFFICIELS :\n"
            + str(documents)
        ]

        # Recherche spécifique des tarifs
        if est_question_prix(question_recherche):

            tarifs = consulter_tarifs(
                question_recherche
            )

            contexte.append(
                "INFORMATIONS TARIFAIRES OFFICIELLES :\n"
                + str(tarifs)
            )

        duree = time.perf_counter() - debut_recherche

        print(
            f"[PERFORMANCE] Recherche documentaire : "
            f"{duree:.2f} seconde(s)"
        )

        return "\n\n".join(contexte)

    except Exception as erreur:

        journaliser_erreur(
            erreur,
            contexte="Récupération du contexte documentaire"
        )

        print(
            "[ERREUR DOCUMENTAIRE]",
            str(erreur)
        )

        return (
            "ERREUR DE CONSULTATION DOCUMENTAIRE. "
            "Les informations officielles ne sont pas accessibles. "
            "Ne fournis aucune information non vérifiée. "
            "Invite l'utilisateur à contacter INTENSE au "
            + TELEPHONE
            + "."
        )


# ============================================================
# 12. JOURNALISATION
# ============================================================

def journaliser_conversation(
    session_id,
    langue,
    question,
    reponse
):
    """
    Enregistre une conversation dans le fichier CSV.
    """

    try:

        enregistrer_conversation(
            session_id,
            langue,
            question,
            reponse
        )

    except Exception as erreur:

        print(
            "[ERREUR JOURNALISATION CONVERSATION]",
            str(erreur)
        )


def journaliser_erreur(erreur, contexte=""):
    """
    Enregistre une erreur technique.
    """

    try:

        enregistrer_erreur(
            erreur,
            contexte=contexte
        )

    except Exception as erreur_logger:

        print(
            "[ERREUR LOGGER]",
            str(erreur_logger)
        )


# ============================================================
# 13. GÉNÉRATION DE LA RÉPONSE
# ============================================================
def reponse_rapide(message, langue="francais"):
    """
    Répond rapidement aux salutations simples.
    Retourne None si le message n'est pas une simple salutation.
    """

    texte = normaliser(message)
    mots = texte.split()

    salutations = {
        "francais": [
            "bonjour", "bonsoir", "salut", "bon matin"
        ],
        "creole": [
            "bonjou", "bonswa", "sak pase"
        ],
        "anglais": [
            "hello", "hi", "hey", "good morning",
            "good afternoon", "good evening"
        ]
    }

    # Éviter de répondre uniquement à une salutation
    # lorsque l'utilisateur pose aussi une question.
    if len(mots) > 4:
        return None

    est_salutation = any(
        texte == normaliser(salutation)
        for salutation in salutations.get(langue, [])
    )

    if not est_salutation:
        return None

    if langue == "creole":
        return (
            "Bonjou ! Byenveni nan INTENSE. "
            "Mwen se Kendy INTENSE AI. "
            "Kijan mwen ka ede w jodi a ?"
        )

    elif langue == "anglais":
        return (
            "Hello! Welcome to INTENSE. "
            "I am Kendy INTENSE AI. "
            "How can I help you today?"
        )

    return (
        "Bonjour et bienvenue chez INTENSE ! "
        "Je suis Kendy INTENSE AI. "
        "Comment puis-je vous aider aujourd'hui ?"
    )
def generer_reponse(
    message,
    historique=None,
    session_id=None
):
    """
    Fonction principale appelée par l'application Gradio.

    Étapes :
    1. Vérification du message.
    2. Détection de la langue.
    3. Réponse rapide si possible.
    4. Recherche dans les documents.
    5. Préparation de l'historique.
    6. Appel à Groq.
    7. Ajout du contact WhatsApp si nécessaire.
    8. Enregistrement de la conversation.
    """

    debut_total = time.perf_counter()

    if not message or not str(message).strip():
        return "Veuillez saisir une question."

    message = str(message).strip()

    # Détection de la langue
    langue = detecter_langue(message)

    # --------------------------------------------------------
    # Réponse rapide aux salutations
    # --------------------------------------------------------

    reponse_directe = reponse_rapide(message)

    if reponse_directe:
        journaliser_conversation(
            session_id,
            langue,
            message,
            reponse_directe
        )
        return reponse_directe

    try:

        # ----------------------------------------------------
        # Recherche documentaire
        # ----------------------------------------------------

        contexte = obtenir_contexte_documentaire(
            message,
            historique
        )

        # ----------------------------------------------------
        # Préparation de l'historique
        # ----------------------------------------------------

        historique_messages = preparer_historique(
            historique
        )

        # ----------------------------------------------------
        # Construction des messages Groq
        # ----------------------------------------------------

        messages = [
            {
                "role": "system",
                "content": INSTRUCTIONS
            },
            {
                "role": "system",
                "content": (
                    "CONTEXTE DOCUMENTAIRE À UTILISER :\n\n"
                    + contexte
                    + "\n\n"
                    "Utilise les informations documentaires pertinentes. "
                    "Si elles ne permettent pas de répondre, indique "
                    "que l'information n'est pas disponible. "
                    "Rédige toute la réponse dans la langue de l'utilisateur. "
                    "Ne mélange jamais le français, le créole haïtien "
                    "et l'anglais. "
                    "Ne fournis pas spontanément les coordonnées "
                    "de contact : l'application les ajoutera si nécessaire."
                )
            }
        ]

        messages.extend(historique_messages)

        messages.append({
            "role": "user",
            "content": message
        })

        # ----------------------------------------------------
        # Appel à Groq
        # ----------------------------------------------------

        debut_groq = time.perf_counter()

        client = obtenir_client()

        completion = client.chat.completions.create(
            model=MODELE_GROQ,
            messages=messages,
            temperature=0.3,
            max_completion_tokens=1200
        )

        duree_groq = time.perf_counter() - debut_groq

        print(
            f"[PERFORMANCE] Temps Groq : "
            f"{duree_groq:.2f} seconde(s)"
        )

        # ----------------------------------------------------
        # Récupération de la réponse
        # ----------------------------------------------------

        reponse = completion.choices[0].message.content

        if not reponse:
            reponse = (
                "Je n'ai pas pu produire une réponse. "
                "Veuillez reformuler votre question."
            )

        reponse = reponse.strip()

        # ----------------------------------------------------
        # Ajout du contact WhatsApp dans la bonne langue
        # ----------------------------------------------------

        if est_question_prix(message):
            reponse = ajouter_contact_whatsapp(
                reponse,
                langue
            )

        # ----------------------------------------------------
        # Enregistrement de la conversation
        # ----------------------------------------------------

        journaliser_conversation(
            session_id,
            langue,
            message,
            reponse
        )

        duree_totale = time.perf_counter() - debut_total

        print(
            f"[PERFORMANCE] Temps total : "
            f"{duree_totale:.2f} seconde(s)"
        )

        return reponse

    except Exception as erreur:

        journaliser_erreur(
            erreur,
            contexte="Génération de la réponse de Kendy INTENSE AI"
        )

        print(
            "[ERREUR ASSISTANT]",
            str(erreur)
        )

        if langue == "creole":
            return (
                "Mwen regrèt sa, gen yon pwoblèm teknik "
                "ki anpeche m reponn kesyon ou an kounye a. "
                "Tanpri kontakte INTENSE nan "
                + TELEPHONE
                + "."
            )

        if langue == "anglais":
            return (
                "Sorry, a technical problem is preventing me "
                "from answering your question right now. "
                "Please contact INTENSE at "
                + TELEPHONE
                + "."
            )

        return (
            "Je suis désolé, un problème technique "
            "m'empêche de répondre à votre question pour le moment. "
            "Veuillez contacter INTENSE au "
            + TELEPHONE
            + "."
        )

    # --------------------------------------------------------
    # Réponse rapide aux salutations
    # --------------------------------------------------------

    reponse_directe = reponse_rapide(message)

    if reponse_directe:

        journaliser_conversation(
            session_id,
            langue,
            message,
            reponse_directe
        )

        return reponse_directe

    try:

        # ----------------------------------------------------
        # Récupération du contexte documentaire
        # ----------------------------------------------------

        contexte = obtenir_contexte_documentaire(
            message,
            historique
        )

        # ----------------------------------------------------
        # Préparation de l'historique
        # ----------------------------------------------------

        historique_messages = preparer_historique(
            historique
        )

        # ----------------------------------------------------
        # Construction des messages pour Groq
        # ----------------------------------------------------

        messages = [
            {
                "role": "system",
                "content": INSTRUCTIONS
            },
            {
                "role": "system",
                "content": (
                    "CONTEXTE DOCUMENTAIRE À UTILISER :\n\n"
                    + contexte
                    + "\n\n"
                    "Ne fournis pas spontanément le numéro de téléphone ou le lien WhatsApp"
                    "dans les réponses tarifaires. L'application ajoutera automatiquement"
                    "les coordonnées de contact si nécessaire."
                )
            }
        ]

        messages.extend(
            historique_messages
        )

        messages.append({
            "role": "user",
            "content": message
        })

        # ----------------------------------------------------
        # Appel à Groq
        # ----------------------------------------------------

        debut_groq = time.perf_counter()

        client = obtenir_client()

        completion = client.chat.completions.create(
            model=MODELE_GROQ,
            messages=messages,
            temperature=0.3,
            max_completion_tokens=1200
        )

        duree_groq = time.perf_counter() - debut_groq

        print(
            f"[PERFORMANCE] Temps Groq : "
            f"{duree_groq:.2f} seconde(s)"
        )

        # ----------------------------------------------------
        # Extraction de la réponse
        # ----------------------------------------------------

        reponse = completion.choices[0].message.content

        if not reponse:
            reponse = (
                "Je n'ai pas pu produire une réponse. "
                "Veuillez reformuler votre question."
            )

        reponse = reponse.strip()

        # ----------------------------------------------------
        # Ajout du contact WhatsApp pour les tarifs
        # ----------------------------------------------------

        if est_question_prix(message):

            reponse = ajouter_contact_whatsapp(
                reponse
            )

        # ----------------------------------------------------
        # Enregistrement de la conversation
        # ----------------------------------------------------

        journaliser_conversation(
            session_id,
            langue,
            message,
            reponse
        )

        duree_totale = time.perf_counter() - debut_total

        print(
            f"[PERFORMANCE] Temps total : "
            f"{duree_totale:.2f} seconde(s)"
        )

        return reponse

    except Exception as erreur:

        journaliser_erreur(
            erreur,
            contexte="Génération de la réponse de Kendy INTENSE AI"
        )

        print(
            "[ERREUR ASSISTANT]",
            str(erreur)
        )

        if langue == "creole":

            return (
                "Mwen regrèt sa, gen yon pwoblèm teknik "
                "ki anpeche m reponn kesyon ou an kounye a. "
                "Tanpri kontakte INTENSE nan "
                + TELEPHONE
                + "."
            )

        if langue == "anglais":

            return (
                "Sorry, a technical problem is preventing me "
                "from answering your question right now. "
                "Please contact INTENSE at "
                + TELEPHONE
                + "."
            )

        return (
            "Je suis désolé, un problème technique "
            "m'empêche de répondre à votre question pour le moment. "
            "Veuillez contacter INTENSE au "
            + TELEPHONE
            + "."
        )


# ============================================================
# 14. TEST EN MODE TERMINAL
# ============================================================

def lancer_test_terminal():
    """
    Permet de tester l'assistant directement dans le terminal.
    """

    print("\n====================================")
    print("       KENDY INTENSE AI")
    print("====================================")
    print("Mode de test en terminal")
    print("Tapez 'quitter' pour arrêter.")
    print("------------------------------------\n")

    historique = []

    session_id = "test_terminal"

    while True:

        question = input("Vous : ").strip()

        if normaliser(question) in [
            "quitter",
            "exit",
            "stop"
        ]:
            print("\nFin du test.")
            break

        if not question:
            continue

        reponse = generer_reponse(
            question,
            historique,
            session_id
        )

        print("\nKendy INTENSE AI :")
        print(reponse)
        print("\n------------------------------------\n")

        historique.append({
            "role": "user",
            "content": question
        })

        historique.append({
            "role": "assistant",
            "content": reponse
        })

        # Limiter la taille de l'historique
        historique = historique[-MAX_MESSAGES_HISTORIQUE:]


# ============================================================
# 15. POINT D'ENTRÉE DU FICHIER
# ============================================================

if __name__ == "__main__":

    print("\n====================================")
    print(" KENDY INTENSE AI - TEST ASSISTANT")
    print("====================================")

    try:

        fichiers = verifier_fichiers()

        print("\nVérification des documents :\n")

        for nom, existe in fichiers.items():

            statut = "DISPONIBLE" if existe else "ABSENT"

            print(f"{nom} : {statut}")

        print("\nVérification de la connexion Groq...")

        obtenir_client()

        print("Connexion Groq : OK")

        lancer_test_terminal()

    except Exception as erreur:

        print("\nUne erreur est survenue :")
        print(str(erreur))

        journaliser_erreur(
            erreur,
            contexte="Démarrage du test terminal"
        )
