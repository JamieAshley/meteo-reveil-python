import requests
import json
import os

def get_meteo_et_citation():
    api_key = "08dccd0d34ce39a19d5e0ef63fb1a4dd"
    ville   = "Antananarivo"
    url     = f"https://api.openweathermap.org/data/2.5/weather?q={ville}&appid={api_key}&units=metric&lang=fr"

    try:
        data = requests.get(url).json()
    except:
        data = {}

    citations_path = "assets/citations_meteo.json"
    etat_path      = "assets/etat_citation.json"

    with open(citations_path, "r", encoding="utf-8") as f:
        citations = json.load(f)

    if os.path.exists(etat_path):
        with open(etat_path, "r", encoding="utf-8") as f:
            etat = json.load(f)
    else:
        etat = {m: 0 for m in citations}

    if "weather" in data and "main" in data:
        meteo    = data["weather"][0]["main"]
        temp     = data["main"]["temp"]
        index    = etat.get(meteo, 0) % len(citations.get(meteo, ["..."]))
        citation = citations.get(meteo, ["..."])[index]
        etat[meteo] = (index + 1) % len(citations.get(meteo, ["..."]))

        with open(etat_path, "w", encoding="utf-8") as f:
            json.dump(etat, f, indent=2, ensure_ascii=False)
    else:
        meteo, temp, citation = "Erreur", "?", "Ciel inconnu — avance avec curiosité."

    return meteo, temp, citation