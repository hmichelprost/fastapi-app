from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def welcome(nom: str):
    return {"message": f"Bienvenue, {nom} !"}
