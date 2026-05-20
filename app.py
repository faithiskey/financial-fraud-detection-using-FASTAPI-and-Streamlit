from fastapi import FastAPI
import numpy as np
import joblib
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).parent

print(BASE_DIR)

model = joblib.load(BASE_DIR / "model" / "xgb_model.pkl")
iso = joblib.load(BASE_DIR / "model" / "isolation_forest.pkl")
scaler = joblib.load(BASE_DIR / "model" / "scaler.pkl")


@app.get("/")
def home():
    return {"message": "FINANCIALFRAUD API Running"}


@app.post("/predict")
def predict(data: dict):

    values = np.array([list(data.values())]).astype(float)

    values = scaler.transform(values)

    anomaly = iso.predict(values)[0]

    pred = model.predict(values)[0]

    return {
        "fraud": int(pred),
        "anomaly": bool(anomaly == -1)
    }