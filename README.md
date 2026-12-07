
# KENDY INTENSE AI 🤖
### Assistant intelligent pour la gestion de l'information d'un centre de formation

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Gradio](https://img.shields.io/badge/Interface-Gradio-orange)
![AI](https://img.shields.io/badge/IA-Groq-green)
![Status](https://img.shields.io/badge/Projet-Académique-purple)

---

## 1. Présentation du projet

**Kendy INTENSE AI** est un assistant virtuel intelligent développé dans le cadre d'un projet académique en intelligence artificielle.

Il est conçu pour accompagner les étudiants, les candidats et les visiteurs de l'Institut de Technologie Numérique du Sud-Est (INTENSE).

L'assistant permet aux utilisateurs d'obtenir rapidement des informations sur les formations, les tarifs, les horaires, les prérequis et les règlements de l'établissement.

L'objectif principal est de faciliter l'accès à l'information et d'améliorer la communication entre l'administration et les utilisateurs grâce à l'intelligence artificielle.

## 2. Business choisi

**Secteur :** Éducation / Université / Centre de formation.

**Entreprise :** INTENSE – Institut de Technologie Numérique du Sud-Est.

INTENSE est un centre de formation spécialisé dans le domaine des technologies numériques et de l'informatique.

Ses activités comprennent notamment :
- La programmation web.
- Le graphisme.
- La bureautique.
- La comptabilité numérique.
- L'intelligence artificielle.
- L'initiation à l'informatique.

Kendy INTENSE AI est développé comme un assistant numérique spécialisé dans les services et les activités de cet établissement.

## 3. Besoin métier

Les candidats et les étudiants ont régulièrement besoin d'informations concernant les activités de l'établissement.

Les demandes concernent principalement :
- Les formations disponibles.
- Les contenus des programmes.
- Les frais d'inscription et les coûts des formations.
- Les horaires et les calendriers.
- Les conditions d'admission.
- Les règlements de l'établissement.

Le traitement manuel de ces demandes peut prendre du temps et mobiliser inutilement le personnel administratif.

**Solution proposée :**

Kendy INTENSE AI automatise une partie de cette assistance en permettant aux utilisateurs de poser leurs questions en langage naturel et de recevoir des réponses adaptées aux informations internes d'INTENSE.

## 4. Fonctionnement de l'assistant

L'application utilise une architecture modulaire développée en Python.

Le fonctionnement général suit les étapes suivantes :

1. L'utilisateur accède à l'application depuis son navigateur.
2. Il s'authentifie à travers l'interface de connexion.
3. Il accède au tableau de bord de Kendy INTENSE AI.
4. Il pose une question dans l'espace conversationnel.
5. Le moteur assistant analyse la demande.
6. Les outils métier sont utilisés pour rechercher les informations nécessaires dans les documents internes.
7. Les informations récupérées sont transmises au modèle d'intelligence artificielle.
8. Le modèle génère une réponse adaptée au contexte d'INTENSE.
9. La conversation et certains événements sont enregistrés dans les fichiers de journalisation.

L'assistant est conçu pour répondre aux questions relatives aux activités d'INTENSE et éviter volontairement les demandes qui sortent de son domaine métier.

## 5. Architecture du projet

Le projet est organisé en plusieurs modules afin de faciliter la maintenance et l'évolution de l'application.

| Fichier / Dossier | Description |
|---|---|
| `app.py` | Interface utilisateur, connexion et tableau de bord Gradio |
| `assistant.py` | Moteur conversationnel et communication avec Groq |
| `auth.py` | Gestion de l'authentification |
| `config.py` | Paramètres et configuration du projet |
| `data_manager.py` | Lecture et gestion des données métier |
| `tools.py` | Outils métier de l'assistant |
| `logger.py` | Enregistrement des conversations et événements |
| `prompts.py` | Instructions et comportement de l'assistant |
| `languages.py` | Gestion des langues |
| `data/` | Documents et ressources métier |
| `assets/` | Images et ressources graphiques |
| `logs/` | Fichiers de journalisation |
| `.env` | Variables d'environnement et clé API |
| `requirements.txt` | Dépendances Python |

## 6. Données utilisées

Pour éviter que l'assistant repose uniquement sur les connaissances générales du modèle linguistique, des documents métier propres à INTENSE sont utilisés.

Les principales ressources comprennent :

| Document | Informations disponibles |
|---|---|
| Formations et tarifs | Liste des formations et prix |
| Planning | Horaires et calendrier des activités |
| Règlements | Règles et procédures de l'établissement |
| Syllabus | Contenus et programmes pédagogiques |

Ces ressources sont exploitées par le gestionnaire de données afin de fournir des informations cohérentes avec les activités de l'établissement.

**Important :** les documents métier doivent être régulièrement actualisés pour garantir la fiabilité des réponses.

## 7. Tools créés

Plusieurs outils spécialisés ont été développés pour permettre à l'assistant d'effectuer des recherches dans les ressources internes.

| Tool | Fonction |
|---|---|
| Recherche des formations | Retrouver les formations disponibles |
| Consultation des tarifs | Fournir les prix des formations |
| Consultation du planning | Rechercher les horaires et les dates |
| Recherche des prérequis | Informer sur les conditions d'accès |
| Recherche documentaire | Exploiter les règlements et les syllabus |

Ces outils permettent de connecter le modèle d'intelligence artificielle aux informations métier de l'établissement.

## 8. Modèle d'intelligence artificielle utilisé

Le projet utilise le modèle :

**openai/gpt-oss-20b**

Ce modèle est accessible à travers l'API Groq.

### Pourquoi ce choix ?

- Bonne compréhension du langage naturel.
- Génération rapide des réponses.
- Compatibilité avec l'intégration Python.
- Possibilité de traiter des questions formulées de différentes manières.
- Accès à un modèle distant sans nécessiter une infrastructure informatique importante.

### Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Python | Langage principal |
| Gradio | Interface web conversationnelle |
| Groq API | Accès au modèle IA |
| openai/gpt-oss-20b | Génération des réponses |
| Pandas / OpenPyXL | Exploitation des données Excel, selon les modules utilisés |
| Python-dotenv | Gestion des variables d'environnement |
| CSV | Journalisation des conversations |

## 9. Installation et exécution du projet

### 9.1 Prérequis

Avant de lancer l'application, il faut disposer de :

- Python 3.10 ou une version compatible avec les dépendances.
- Git.
- Une connexion Internet.
- Une clé API Groq.

### 9.2 Cloner le dépôt

```bash
git clone https://github.com/kendybichotte/kendy-intense-ai.git
```

Accéder au dossier :

```bash
cd kendy-intense-ai
```

### 9.3 Créer un environnement virtuel

```bash
python -m venv venv
```

Activer l'environnement sous Windows :

```bash
venv\Scripts\activate
```

Sous Linux ou macOS :

```bash
source venv/bin/activate
```

### 9.4 Installer les dépendances

```bash
pip install -r requirements.txt
```

### 9.5 Configurer la clé API

Créer un fichier `.env` à la racine du projet :

```env
GROQ_API_KEY=votre_cle_api_groq
```

Remplacer `votre_cle_api_groq` par votre véritable clé API.

**Sécurité :** ne jamais publier le fichier `.env` sur GitHub. Il doit être exclu du dépôt grâce au fichier `.gitignore`.

### 9.6 Lancer l'application

Exécuter la commande :

```bash
python app.py
```

Une adresse locale sera affichée dans le terminal.

Ouvrir cette adresse dans un navigateur pour accéder à Kendy INTENSE AI.

## 10. Déploiement

L'application est destinée à être déployée sur **Hugging Face Spaces**.

Le déploiement permet aux utilisateurs d'accéder à l'assistant depuis Internet sans devoir installer Python sur leur ordinateur.

Les principales étapes sont :

1. Créer un compte Hugging Face.
2. Créer un Space.
3. Choisir le SDK Gradio.
4. Ajouter les fichiers du projet.
5. Configurer la variable secrète `GROQ_API_KEY` dans les paramètres du Space.
6. Installer les dépendances nécessaires.
7. Lancer et tester l'application en ligne.

**URL de l'application :** À compléter après le déploiement.

## 11. Limites connues

Malgré ses fonctionnalités, Kendy INTENSE AI présente certaines limites :

- L'assistant dépend de la disponibilité de l'API Groq.
- Une connexion Internet est nécessaire pour utiliser le modèle distant.
- La qualité des réponses dépend de l'exactitude et de l'actualisation des documents métier.
- Le modèle peut produire des réponses imprécises lorsque les informations sont insuffisantes.
- Les inscriptions automatiques et la gestion complète des dossiers étudiants ne sont pas encore intégrées.
- Le système nécessite des améliorations supplémentaires en matière de sécurité et de gestion des utilisateurs.
- Les performances peuvent varier selon la disponibilité du service API.

## 12. Améliorations futures

Les évolutions envisagées sont :

- Intégration d'une base de données pour gérer les étudiants.
- Automatisation des inscriptions.
- Ajout d'un système de suivi des demandes.
- Intégration d'un espace administratif avancé.
- Amélioration de la recherche documentaire.
- Ajout de nouvelles fonctionnalités pédagogiques.
- Renforcement de la sécurité et de la protection des données.

## 13. Auteur et contexte académique

**Nom du projet :** Kendy INTENSE AI  
**Auteur :** Kendy BICHOTTE  
**Organisation :** INTENSE – Institut de Technologie Numérique du Sud-Est  
**Domaine :** Intelligence artificielle et développement logiciel  
**Année académique :** 2026–2027

---

* Kendy INTENSE AI – L'intelligence artificielle au service de l'éducation et de la formation numérique.*
