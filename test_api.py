
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

cle = os.getenv("GROQ_API_KEY")

if not cle:
    print("Erreur : clé API Groq introuvable.")
else:
    try:
        client = Groq(api_key=cle)

        reponse = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Tu es Kendy INTENSE AI, "
                        "l'assistant virtuel de l'institut INTENSE. "
                        "Tu réponds en français, créole haïtien "
                        "ou anglais selon la langue de l'utilisateur."
                    )
                },
                {
                    "role": "user",
                    "content": "Bonjour ! Présente-toi brièvement."
                }
            ]
        )

        print("\nConnexion à Groq réussie !")
        print(reponse.choices[0].message.content)

    except Exception as erreur:
        print("\nErreur de connexion à Groq :", erreur)
