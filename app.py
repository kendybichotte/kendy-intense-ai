import os
import gradio as gr
from pathlib import Path
from uuid import uuid4

from assistant import generer_reponse, detecter_langue
from logger import enregistrer_satisfaction
from config import NOM_APPLICATION, NOM_INSTITUTION
from auth import verifier_identifiants


# ============================================================
# 1. CONFIGURATION GENERALE
# ============================================================

BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "logo_intense.webp"

if not LOGO_PATH.is_file():
    raise FileNotFoundError(f"Logo INTENSE introuvable : {LOGO_PATH}")

CONTACT_TELEPHONE = "+509 38144090"


# ============================================================
# 2. IDENTITE VISUELLE INTENSE
# ============================================================

BLEU = "#0263BB"
VERT = "#019332"
ROUGE = "#E90001"
GRIS = "#414141"
FOND = "#F3F6FA"
BLANC = "#FFFFFF"


# ============================================================
# 3. CSS COMPLET
# ============================================================

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --intense-blue: #0263BB;
    --intense-green: #019332;
    --intense-red: #E90001;
    --intense-gray: #414141;
    --background: #F3F6FA;
    --white: #FFFFFF;
    --border: #DCE3EA;
    --text-dark: #263445;
    --text-muted: #64748B;
}

html, body, .gradio-container, .gradio-container * {
    font-family: 'Inter', 'Segoe UI', Arial, sans-serif !important;
}

body, .gradio-container {
    background: var(--background) !important;
    color: var(--text-dark) !important;
}

.gradio-container {
    max-width: 1500px !important;
    margin: auto !important;
}

.gradio-container h1,
.gradio-container h2,
.gradio-container h3,
.gradio-container h4 {
    color: var(--intense-blue);
    font-weight: 700;
}

.gradio-container .prose,
.gradio-container .prose p,
.gradio-container .prose li,
.gradio-container .prose strong,
.gradio-container .prose span {
    color: var(--text-dark) !important;
}

/* =====================================================
   CONNEXION
   ===================================================== */

#login-screen {
    min-height: 85vh;
    justify-content: center;
    align-items: center;
}

#login-card {
    background: white !important;
    border: 1px solid var(--border);
    border-top: 5px solid var(--intense-blue);
    border-radius: 20px;
    padding: 30px;
    max-width: 470px;
    width: 100%;
    margin: auto;
    box-shadow: 0 10px 35px rgba(30, 60, 90, 0.09);
}

#login-logo {
    background: white !important;
    border-radius: 12px;
    margin: auto;
}

#login-logo img,
#dashboard-logo img {
    object-fit: contain !important;
}

#login-title h1 {
    color: var(--intense-blue) !important;
    font-size: 28px;
    font-weight: 800;
    text-align: center;
}

#login-subtitle,
#login-subtitle p {
    color: var(--intense-gray) !important;
    text-align: center;
    font-size: 14px;
}

#login-card input {
    background: white !important;
    color: #263445 !important;
    border: 1px solid var(--border) !important;
    border-radius: 9px !important;
    min-height: 45px;
}

#login-card input::placeholder {
    color: #8492A3 !important;
}

#login-card input:focus {
    border-color: var(--intense-blue) !important;
}

#login-card button {
    background: var(--intense-blue) !important;
    color: white !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    min-height: 45px;
}

#login-card button:hover {
    background: #014F99 !important;
}

#login-footer,
#login-footer p {
    color: var(--intense-green) !important;
    text-align: center;
    font-size: 13px;
    font-weight: 600;
}

/* =====================================================
   MENU LATERAL
   ===================================================== */

#sidebar {
    background: white !important;
    border: 1px solid var(--border);
    border-left: 5px solid var(--intense-blue);
    border-radius: 15px;
    padding: 22px;
    min-height: 620px;
}

#sidebar h2 {
    color: var(--intense-blue) !important;
    font-size: 20px;
    font-weight: 800;
}

#sidebar p {
    color: var(--intense-gray) !important;
    font-size: 14px;
    line-height: 1.7;
}

#sidebar hr {
    border-color: var(--border);
}

#dashboard-logo {
    background: white !important;
    border-radius: 12px;
    padding: 8px;
    border: 1px solid var(--border);
}

/* =====================================================
   EN-TETE
   ===================================================== */

#hero {
    background: linear-gradient(120deg, #0263BB, #1680CE) !important;
    color: white !important;
    padding: 35px;
    border-radius: 17px;
    margin-bottom: 22px;
    border-bottom: 5px solid var(--intense-green);
}

#hero h1 {
    color: white !important;
    font-size: 30px;
    font-weight: 800;
}

#hero p {
    color: #F0F7FF !important;
    line-height: 1.7;
}

/* =====================================================
   CARTES DE FORMATION
   ===================================================== */

.course-card {
    background: white !important;
    border: 1px solid var(--border);
    border-top: 4px solid var(--intense-blue);
    border-radius: 14px;
    padding: 22px;
    min-height: 145px;
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.course-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 22px rgba(30, 60, 90, 0.08);
}

.course-card h3 {
    color: var(--intense-blue) !important;
    font-size: 18px;
    font-weight: 700;
}

.course-card p {
    color: var(--intense-gray) !important;
    font-size: 14px;
    line-height: 1.7;
}

/* =====================================================
   BOUTONS
   ===================================================== */

.gradio-container button.primary {
    background: var(--intense-blue) !important;
    color: white !important;
    border: none !important;
    border-radius: 9px !important;
    font-weight: 600 !important;
}

.gradio-container button.primary:hover {
    background: #014F99 !important;
}

#send-button button {
    min-height: 48px;
    border-radius: 10px !important;
    font-weight: 700 !important;
}

#new-chat-button button {
    border-radius: 10px !important;
}

/* =====================================================
   ESPACE DE CONVERSATION - THEME SOMBRE
   ===================================================== */

#chat-section {
    background: #FFFFFF !important;
    border: 1px solid var(--border);
    border-top: 5px solid var(--intense-blue);
    border-radius: 17px;
    padding: 24px;
    margin-top: 25px;
    box-shadow: 0 5px 18px rgba(30, 60, 90, 0.06);
}

#chat-section h2,
#chat-section h3 {
    color: var(--intense-blue) !important;
    font-weight: 800 !important;
}

#chat-section > div > p {
    color: var(--intense-gray) !important;
    line-height: 1.7;
}

/* Fond noir de la fenêtre */

#chat-window {
    background: #080B10 !important;
    border: 1px solid #27313D !important;
    border-radius: 14px !important;
    overflow: hidden !important;
    padding: 12px !important;
}

/* Fond des zones internes du chatbot */

#chat-window > div,
#chat-window [class*="message-wrap"],
#chat-window [class*="message-row"] {
    background: transparent !important;
}

/* Style général des messages */

#chat-window .message {
    border-radius: 13px !important;
    line-height: 1.7 !important;
    padding: 12px 15px !important;
    margin-bottom: 12px !important;
}

/* Texte blanc dans la conversation */

#chat-window .message,
#chat-window .message p,
#chat-window .message span,
#chat-window .message strong,
#chat-window .message li,
#chat-window .message em,
#chat-window .message code,
#chat-window .prose,
#chat-window .prose p,
#chat-window .prose li,
#chat-window .prose strong,
#chat-window .prose em {
    color: #FFFFFF !important;
    line-height: 1.7 !important;
}

/* Message de l'utilisateur */

#chat-window .message.user,
#chat-window [data-testid="user"],
#chat-window [data-testid="user-message"] {
    background: #064F91 !important;
    color: #FFFFFF !important;
    border: 1px solid #1678C7 !important;
    border-radius: 13px !important;
}

/* Message de Kendy INTENSE AI */

#chat-window .message.bot,
#chat-window [data-testid="bot"],
#chat-window [data-testid="bot-message"] {
    background: #202833 !important;
    color: #FFFFFF !important;
    border: 1px solid #354252 !important;
    border-left: 4px solid var(--intense-green) !important;
    border-radius: 13px !important;
}

/* Titres dans les réponses */

#chat-window .prose h1,
#chat-window .prose h2,
#chat-window .prose h3,
#chat-window .prose h4 {
    color: #70B7FF !important;
}

/* Liens dans les réponses */

#chat-window a {
    color: #70B7FF !important;
    font-weight: 600 !important;
}

/* Tableaux dans les réponses */

#chat-window table,
#chat-window th,
#chat-window td {
    color: white !important;
    border-color: #475569 !important;
}

/* Icônes de la fenêtre de conversation */

#chat-window button {
    color: white !important;
}

/* =====================================================
   CHAMP DE SAISIE SOMBRE
   ===================================================== */

#chat-input textarea,
#chat-input input {
    background: #111820 !important;
    color: #FFFFFF !important;
    border: 1px solid #354252 !important;
    border-radius: 10px !important;
    min-height: 48px !important;
    caret-color: #FFFFFF !important;
    font-size: 14px !important;
}

#chat-input textarea::placeholder,
#chat-input input::placeholder {
    color: #A5B2C2 !important;
    opacity: 1 !important;
}

#chat-input textarea:focus,
#chat-input input:focus {
    border-color: var(--intense-blue) !important;
    box-shadow: 0 0 0 2px rgba(2, 99, 187, 0.25) !important;
}

/* Texte de l'aide */

.chat-help,
.chat-help p {
    color: #64748B !important;
    font-size: 12px;
    margin-top: 4px;
}

/* =====================================================
   SATISFACTION
   ===================================================== */

#satisfaction-message,
#satisfaction-message p {
    color: var(--intense-green) !important;
    font-size: 13px;
    font-weight: 600;
}

/* =====================================================
   CONTACT
   ===================================================== */

#contact {
    background: #EAF3FC !important;
    border-left: 5px solid var(--intense-green);
    border-radius: 14px;
    padding: 22px;
    margin-top: 22px;
}

#contact h3 {
    color: var(--intense-blue) !important;
}

#contact p {
    color: var(--intense-gray) !important;
}

#contact a {
    color: var(--intense-blue) !important;
    font-weight: 700;
}

/* =====================================================
   PIED DE PAGE
   ===================================================== */

.footer {
    text-align: center;
    color: #64748B !important;
    font-size: 12px;
    padding: 22px;
}

/* =====================================================
   RESPONSIVE
   ===================================================== */

@media (max-width: 700px) {
    #login-card {
        padding: 20px;
        margin: 12px;
    }

    #login-title h1 {
        font-size: 23px;
    }

    #hero {
        padding: 23px;
    }

    #hero h1 {
        font-size: 23px;
    }

    #sidebar {
        min-height: auto;
    }

    #chat-section {
        padding: 14px;
    }

    #chat-window {
        min-height: 350px;
    }
}
"""


# ============================================================
# 4. FONCTION DE CONNEXION
# ============================================================

def connecter(username, password):

    username = (username or "").strip()

    if not username or not password:
        return (
            gr.update(visible=True),
            gr.update(visible=False),
            "Veuillez remplir tous les champs.",
            username,
            "",
            False
        )

    if verifier_identifiants(username, password):
        return (
            gr.update(visible=False),
            gr.update(visible=True),
            "Connexion réussie !",
            "",
            "",
            True
        )

    return (
        gr.update(visible=True),
        gr.update(visible=False),
        "Identifiant ou mot de passe incorrect.",
        username,
        "",
        False
    )


# ============================================================
# 5. FONCTION DE DECONNEXION
# ============================================================

def deconnecter():

    return (
        gr.update(visible=True),
        gr.update(visible=False),
        "Vous êtes déconnecté.",
        "",
        "",
        False
    )


# ============================================================
# 6. GESTION DES CONVERSATIONS
# ============================================================

def discuter(message, historique, session_id):

    historique = historique or []

    if not session_id:
        session_id = str(uuid4())

    if not message or not message.strip():
        return (
            historique,
            "",
            "",
            "",
            session_id,
            ""
        )

    message = message.strip()
    langue = detecter_langue(message)

    try:
        reponse = generer_reponse(
            message=message,
            historique=historique,
            session_id=session_id
        )

    except Exception as erreur:
        print("Erreur pendant la génération de réponse :", erreur)

        reponse = (
            "Une erreur est survenue lors du traitement de votre "
            "question. Veuillez réessayer ou contacter INTENSE "
            "au +509 38144090."
        )

    historique = historique + [
        {"role": "user", "content": message},
        {"role": "assistant", "content": reponse}
    ]

    return (
        historique,
        "",
        message,
        langue,
        session_id,
        ""
    )


# ============================================================
# 7. GESTION DE LA SATISFACTION
# ============================================================

def enregistrer_avis(satisfaction, question, langue, session_id):

    if not question:
        return "Veuillez d'abord poser une question."

    try:
        resultat = enregistrer_satisfaction(
            satisfaction=satisfaction,
            question=question,
            langue=langue,
            session_id=session_id
        )

        if resultat:
            if satisfaction == "satisfait":
                return "Merci ! Votre avis positif a bien été enregistré."

            return (
                "Merci pour votre retour. "
                "Nous allons chercher à améliorer notre assistant."
            )

        return "Impossible d'enregistrer votre avis."

    except Exception as erreur:
        print("Erreur de satisfaction :", erreur)
        return "Une erreur est survenue lors de l'enregistrement."


def marquer_satisfait(question, langue, session_id):

    return enregistrer_avis(
        "satisfait",
        question,
        langue,
        session_id
    )


def marquer_non_satisfait(question, langue, session_id):

    return enregistrer_avis(
        "non_satisfait",
        question,
        langue,
        session_id
    )


# ============================================================
# 8. NOUVELLE CONVERSATION
# ============================================================

def nouvelle_conversation():

    nouvel_id = str(uuid4())

    return (
        [],
        "",
        "",
        "",
        nouvel_id,
        ""
    )


# ============================================================
# 9. THEME GRADIO
# ============================================================

THEME = gr.themes.Soft(
    primary_hue="blue",
    secondary_hue="green",
    neutral_hue="slate"
)


# ============================================================
# 10. CREATION DE L'APPLICATION
# ============================================================

with gr.Blocks(title=NOM_APPLICATION) as application:

    # ETATS DE SESSION

    authentifie = gr.State(False)
    session_id = gr.State("")

    derniere_question = gr.State("")
    derniere_langue = gr.State("")

    # ========================================================
    # ECRAN DE CONNEXION
    # ========================================================

    with gr.Column(
        visible=True,
        elem_id="login-screen"
    ) as login_screen:

        with gr.Column(elem_id="login-card"):

            gr.Image(
                value=str(LOGO_PATH),
                label=None,
                show_label=False,
                container=False,
                interactive=False,
                height=115,
                elem_id="login-logo"
            )

            gr.Markdown(
                "# Kendy INTENSE AI",
                elem_id="login-title"
            )

            gr.Markdown(
                "Votre assistant intelligent dédié à INTENSE.",
                elem_id="login-subtitle"
            )

            gr.Markdown("### Connectez-vous à votre espace")

            username = gr.Textbox(
                label="Identifiant",
                placeholder="Entrez votre identifiant",
                max_lines=1
            )

            password = gr.Textbox(
                label="Mot de passe",
                placeholder="Entrez votre mot de passe",
                type="password",
                max_lines=1
            )

            login_button = gr.Button(
                "Se connecter",
                variant="primary",
                size="lg"
            )

            login_message = gr.Markdown()

            gr.Markdown(
                NOM_INSTITUTION,
                elem_id="login-footer"
            )

            gr.Markdown(
                "© 2026 Kendy INTENSE AI - INTENSE",
                elem_classes=["footer"]
            )

    # ========================================================
    # TABLEAU DE BORD
    # ========================================================

    with gr.Column(visible=False) as dashboard:

        with gr.Row(equal_height=False):

            # MENU LATERAL

            with gr.Column(scale=1, min_width=210):

                gr.Image(
                    value=str(LOGO_PATH),
                    label=None,
                    show_label=False,
                    container=False,
                    interactive=False,
                    height=100,
                    elem_id="dashboard-logo"
                )

                gr.HTML("""
                <div id="sidebar">
                    <h2>KENDY INTENSE AI</h2>
                    <p>Assistant intelligent d'INTENSE</p>
                    <hr>
                    <p>⌂ &nbsp; Accueil</p>
                    <p>✦ &nbsp; Assistant IA</p>
                    <p>▣ &nbsp; Formations</p>
                    <p>✉ &nbsp; Contact</p>
                    <hr>
                    <p>
                        Institut de Technologie Numérique
                        du Sud-Est
                    </p>
                    <p><small>Votre partenaire numérique</small></p>
                </div>
                """)

                logout_button = gr.Button(
                    "Se déconnecter",
                    variant="secondary"
                )

            # CONTENU PRINCIPAL

            with gr.Column(scale=4):

                # EN-TETE

                gr.HTML("""
                <div id="hero">
                    <p>BIENVENUE SUR VOTRE ESPACE INTELLIGENT</p>
                    <h1>Bienvenue sur Kendy INTENSE AI</h1>
                    <p>
                        Votre assistant numérique dédié à
                        l'Institut de Technologie Numérique
                        du Sud-Est.
                    </p>
                    <p>
                        Découvrez nos formations, obtenez des
                        informations sur les inscriptions et
                        trouvez des réponses à vos questions.
                    </p>
                </div>
                """)

                # PRESENTATION

                gr.Markdown("""
                ## Votre espace d'information

                Kendy INTENSE AI est conçu pour faciliter
                l'accès aux informations et aux services
                proposés par INTENSE.
                """)

                # FORMATIONS

                gr.Markdown("## Nos domaines de formation")

                with gr.Row():

                    with gr.Column():
                        gr.HTML("""
                        <div class="course-card">
                            <h3>Programmation Web</h3>
                            <p>
                                Découvrez le développement de sites
                                et d'applications web.
                            </p>
                        </div>
                        """)

                    with gr.Column():
                        gr.HTML("""
                        <div class="course-card">
                            <h3>Windows et Bureautique</h3>
                            <p>
                                Maîtrisez les outils informatiques
                                essentiels.
                            </p>
                        </div>
                        """)

                with gr.Row():

                    with gr.Column():
                        gr.HTML("""
                        <div class="course-card">
                            <h3>Graphic Design</h3>
                            <p>
                                Développez vos compétences
                                en création graphique.
                            </p>
                        </div>
                        """)

                    with gr.Column():
                        gr.HTML("""
                        <div class="course-card">
                            <h3>Intelligence Artificielle</h3>
                            <p>
                                Explorez les outils et applications
                                de l'intelligence artificielle.
                            </p>
                        </div>
                        """)

                with gr.Row():

                    with gr.Column():
                        gr.HTML("""
                        <div class="course-card">
                            <h3>Comptabilité numérique</h3>
                            <p>
                                Découvrez les outils numériques
                                de gestion comptable.
                            </p>
                        </div>
                        """)

                # ====================================================
                # ASSISTANT IA
                # ====================================================

                with gr.Column(elem_id="chat-section"):

                    gr.Markdown("## 🤖 Kendy INTENSE AI")

                    gr.Markdown(
                        "Posez vos questions sur les formations, "
                        "les inscriptions et les services d'INTENSE."
                    )

                    chatbot = gr.Chatbot(
                        label="Conversation avec Kendy INTENSE AI",
                        height=480,
                        elem_id="chat-window"
                    )

                    with gr.Row(equal_height=True):

                        champ_message = gr.Textbox(
                            placeholder="Écrivez votre question puis appuyez sur Entrée...",
                            label="Votre question",
                            scale=5,
                            lines=1,
                            max_lines=1,
                            elem_id="chat-input"
                        )

                        bouton_envoyer = gr.Button(
                            "Envoyer",
                            variant="primary",
                            scale=1,
                            elem_id="send-button"
                        )

                    gr.Markdown(
                        "Appuyez sur **Entrée** pour envoyer votre message.",
                        elem_classes=["chat-help"]
                    )

                    bouton_nouvelle_conversation = gr.Button(
                        "Nouvelle conversation",
                        variant="secondary",
                        elem_id="new-chat-button"
                    )

                    # EVALUATION DE LA REPONSE

                    gr.Markdown(
                        "### Cette réponse vous a-t-elle aidé ?"
                    )

                    with gr.Row():

                        bouton_satisfait = gr.Button(
                            "👍 Satisfait",
                            variant="primary"
                        )

                        bouton_non_satisfait = gr.Button(
                            "👎 Non satisfait",
                            variant="secondary"
                        )

                    message_satisfaction = gr.Markdown(
                        elem_id="satisfaction-message"
                    )

                    # EVENEMENTS DU CHATBOT

                    sorties_chat = [
                        chatbot,
                        champ_message,
                        derniere_question,
                        derniere_langue,
                        session_id,
                        message_satisfaction
                    ]

                    entrees_chat = [
                        champ_message,
                        chatbot,
                        session_id
                    ]

                    bouton_envoyer.click(
                        fn=discuter,
                        inputs=entrees_chat,
                        outputs=sorties_chat
                    )

                    champ_message.submit(
                        fn=discuter,
                        inputs=entrees_chat,
                        outputs=sorties_chat
                    )

                    # NOUVELLE CONVERSATION

                    bouton_nouvelle_conversation.click(
                        fn=nouvelle_conversation,
                        inputs=None,
                        outputs=sorties_chat
                    )

                    # ENREGISTREMENT DES AVIS

                    bouton_satisfait.click(
                        fn=marquer_satisfait,
                        inputs=[
                            derniere_question,
                            derniere_langue,
                            session_id
                        ],
                        outputs=message_satisfaction
                    )

                    bouton_non_satisfait.click(
                        fn=marquer_non_satisfait,
                        inputs=[
                            derniere_question,
                            derniere_langue,
                            session_id
                        ],
                        outputs=message_satisfaction
                    )

                # ====================================================
                # CONTACT
                # ====================================================

                gr.HTML("""
                <div id="contact">
                    <h3>Besoin de plus d'informations ?</h3>
                    <p>
                        Notre équipe est disponible pour
                        vous accompagner.
                    </p>
                    <p>
                        Téléphone :
                        <a href="tel:+50938144090">
                            +509 38144090
                        </a>
                    </p>
                    <p>
                        Institut de Technologie Numérique
                        du Sud-Est (INTENSE)
                    </p>
                </div>

                <div class="footer">
                    © 2026 Kendy INTENSE AI - INTENSE.
                    Tous droits réservés.
                </div>
                """)

    # ========================================================
    # 11. EVENEMENTS DE CONNEXION
    # ========================================================

    login_button.click(
        fn=connecter,
        inputs=[username, password],
        outputs=[
            login_screen,
            dashboard,
            login_message,
            username,
            password,
            authentifie
        ]
    )

    password.submit(
        fn=connecter,
        inputs=[username, password],
        outputs=[
            login_screen,
            dashboard,
            login_message,
            username,
            password,
            authentifie
        ]
    )

    # ========================================================
    # 12. EVENEMENT DE DECONNEXION
    # ========================================================

    logout_button.click(
        fn=deconnecter,
        outputs=[
            login_screen,
            dashboard,
            login_message,
            username,
            password,
            authentifie
        ]
    )


# ============================================================
# 13. LANCEMENT DE L'APPLICATION
# ============================================================

if __name__ == "__main__":

    application.launch(
    theme=THEME,
    css=CSS,
    server_name="0.0.0.0",
    server_port=int(os.environ.get("PORT", 7860))
)
