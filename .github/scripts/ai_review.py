import os
from openai import OpenAI

# Connexion à l'API GitHub Models
client = OpenAI(
    base_url="https://models.inference.ai.azure.com",
    api_key=os.environ.get("GH_MODELS_TOKEN") or os.environ.get("GITHUB_TOKEN"),
)

response = client.chat.completions.create(
    messages=[
        {
            "role": "system",
            "content": "Tu es un assistant de revue de code spécialisé dans la gestion de notes.",
        },
        {
            "role": "user",
            "content": "Analyse le projet et vérifie le bon fonctionnement du système de notes.",
        },
    ],
    model="gpt-4o-mini",
    temperature=1,
    max_tokens=4096,
    top_p=1
)

print(response.choices[0].message.content)