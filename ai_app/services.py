import os
from groq import Groq  # Importe la bibliothèque pour parler à l'API Groq

# ⚠️ IMPORTANT: ne jamais exposer ta clé API en public
# La clé API doit être définie dans une variable d'environnement GROQ_API_KEY
client = Groq(api_key=os.environ.get('GROQ_API_KEY'))


def get_ai_response(text):
    try:
        # Envoi de la requête au modèle Llama 3
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                # System : Définit les règles et la personnalité de l'IA
                {
                    "role": "system",
                    "content": "Tu es un expert informatique..."
                },
                # User : Le message envoyé par l'utilisateur
                {
                    "role": "user",
                    "content": text
                }
            ]
        )

        # Retourne uniquement le texte de la réponse
        return completion.choices[0].message.content

    except Exception as e:
        return "Erreur technique."
