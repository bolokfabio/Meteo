from fastapi import FastAPI, Form
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
import pandas as pd

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")

# database sensori meteo
df = pd.DataFrame(columns=["citta", "temperatura"])


@app.get("/")
def home():
    return FileResponse("static/index.html")


# =========================
# 🔵 INSERIMENTO DATI METEO
# =========================

@app.get("/meteo")
def meteo_get(citta: str, temperatura: float):

    global df

    df = pd.concat([
        df,
        pd.DataFrame([[citta, temperatura]], columns=["citta", "temperatura"])
    ], ignore_index=True)

    return {"messaggio": "dati inseriti GET"}


@app.post("/meteo")
def meteo_post(citta: str = Form(...), temperatura: float = Form(...)):

    global df

    df = pd.concat([
        df,
        pd.DataFrame([[citta, temperatura]], columns=["citta", "temperatura"])
    ], ignore_index=True)

    return {"messaggio": "dati inseriti POST"}


# =========================
# 🔵 ANALISI METEO
# =========================

@app.get("/analisi")
def analisi_get():

    if len(df) == 0:
        return {"stato": "nessun dato"}

    temp = df["temperatura"].iloc[-1]

    if temp < 10:
        stato = "freddo"
    elif temp < 25:
        stato = "mite"
    else:
        stato = "caldo"

    return {"stato": stato, "metodo": "GET"}


@app.post("/analisi")
def analisi_post():

    if len(df) == 0:
        return {"stato": "nessun dato"}

    temp = df["temperatura"].iloc[-1]

    if temp < 10:
        stato = "freddo"
    elif temp < 25:
        stato = "mite"
    else:
        stato = "caldo"

    return {"stato": stato, "metodo": "POST"}


# =========================
# 🔵 CITTA' CRITICHE
# =========================

@app.get("/critiche")
def critiche_get():

    critiche = df[(df["temperatura"] < 0) | (df["temperatura"] > 35)]
    return critiche.to_dict(orient="records")


@app.post("/critiche")
def critiche_post():

    critiche = df[(df["temperatura"] < 0) | (df["temperatura"] > 35)]
    return critiche.to_dict(orient="records")