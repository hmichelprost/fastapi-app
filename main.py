import os
from fastapi import FastAPI
from pydantic import BaseModel
from google import genai

app = FastAPI()

# 1. On configure la clé API (Remplacez par votre vraie clé)
# Idéalement, on utilise un fichier .env, mais pour le premier test on peut la mettre ici
os.environ["GEMINI_API_KEY"] = "AQ.Ab8RN6LiJ7IAd3QPZmK66Mtii3Vl9sQfHl9XtfBWuFOrccgKRQ"

# 2. On initialise le client Gemini
client = genai.Client()

# 3. On définit le format de la question que le site web va envoyer (JSON)
class ChatRequest(BaseModel):
    message: str

# 4. La route POST que votre site WordPress viendra appeler
@app.post("/chat")
def interroger_agent(request: ChatRequest):
    try:
        # On envoie la question au modèle le plus rapide et adapté (Gemini 2.5 Flash)
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=request.message,
        )
        # On renvoie la réponse de l'IA au format JSON
        return {"reponse": response.text}
        
    except Exception as e:
        return {"erreur": str(e)}