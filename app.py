from fastapi import FastAPI, UploadFile, File
import numpy as np
import joblib
from pathlib import Path
import pandas as pd
import json
import os

app = FastAPI()

BASE_DIR = Path(__file__).parent

model = joblib.load(BASE_DIR / "model" / "xgb_model.pkl")
iso = joblib.load(BASE_DIR / "model" / "isolation_forest.pkl")

UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(exist_ok=True)


@app.get("/")
def home():
    return {"message": "FINANCIAL FRAUD API Running with Document Validation"}


# ---------------------------
# 1. Existing prediction endpoint
# ---------------------------
@app.post("/predict")
def predict(data: dict):

    type_mapping = {
        "PAYMENT": 0,
        "TRANSFER": 1,
        "CASH_OUT": 2,
        "DEBIT": 3,
        "CASH_IN": 4
    }

    values = np.array([[
        data["step"],
        type_mapping[data["type"]],
        data["amount"],
        data["oldbalanceOrg"],
        data["newbalanceOrig"],
        data["oldbalanceDest"],
        data["newbalanceDest"]
    ]])

    anomaly = iso.predict(values)[0]
    pred = model.predict(values)[0]

    return {
        "fraud": int(pred),
        "anomaly": bool(anomaly == -1)
    }


# ---------------------------
# 2. NEW: Upload financial records
# ---------------------------
@app.post("/upload-financial-records")
async def upload_file(file: UploadFile = File(...)):

    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as f:
        f.write(await file.read())

    # Assume CSV for now (you can extend to PDF later)
    df = pd.read_csv(file_path)

    fraud_results = []
    anomaly_results = []

    type_mapping = {
        "PAYMENT": 0,
        "TRANSFER": 1,
        "CASH_OUT": 2,
        "DEBIT": 3,
        "CASH_IN": 4
    }

    for _, row in df.iterrows():

        values = np.array([[
            row["step"],
            type_mapping.get(row["type"], -1),
            row["amount"],
            row["oldbalanceOrg"],
            row["newbalanceOrig"],
            row["oldbalanceDest"],
            row["newbalanceDest"]
        ]])

        anomaly = iso.predict(values)[0]
        pred = model.predict(values)[0]

        fraud_results.append(int(pred))
        anomaly_results.append(bool(anomaly == -1))

    df["fraud"] = fraud_results
    df["anomaly"] = anomaly_results

    fraud_count = sum(fraud_results)
    anomaly_count = sum(anomaly_results)

    report = {
        "total_records": len(df),
        "fraud_cases": fraud_count,
        "anomaly_cases": anomaly_count,
        "status": "NO FRAUD DETECTED" if fraud_count == 0 else "FRAUD DETECTED",
        "file_processed": file.filename
    }

    report_path = UPLOAD_DIR / f"report_{file.filename}.json"

    with open(report_path, "w") as f:
        json.dump(report, f, indent=4)

    return {
        "message": "File processed successfully",
        "report": report,
        "download_report_path": str(report_path)
    }