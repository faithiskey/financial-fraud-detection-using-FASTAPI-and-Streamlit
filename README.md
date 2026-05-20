###Financial Fraud Detection System (FastAPI + Streamlit + Machine Learning)
## Overview

This project is an end-to-end Financial Fraud Detection System that uses machine learning to detect suspicious transactions in real-time. It combines a FastAPI backend for model inference and a Streamlit web app for an interactive user interface.

The system predicts whether a transaction is legitimate or potentially fraudulent using a trained XGBoost model and an Isolation Forest anomaly detector.

## Live Features
Real-time fraud prediction API
Interactive Streamlit dashboard
Anomaly detection + classification hybrid model
User-friendly transaction input form
Instant fraud/legitimate classification output

## Machine Learning Approach

The system uses a two-layer detection approach:

1. Anomaly Detection
Model: Isolation Forest
Purpose: Detect unusual transaction behavior
2. Fraud Classification
Model: XGBoost Classifier
Purpose: Predict whether transaction is fraudulent

Only transactions flagged as anomalies are passed to the classification model.

## Tech Stack
Python
FastAPI (Backend API)
Streamlit (Frontend UI)
Scikit-learn
XGBoost
NumPy
Pandas
Joblib

## Project Structure

FINANCIALfraud_FASTAPI/
│
├── app.py                  # FastAPI backend
├── streamlit_app.py       # Streamlit frontend
├── model/
│   ├── xgb_model.pkl
│   ├── isolation_forest.pkl
│   └── scaler.pkl
│
├── venv/                  # Virtual environment (ignored)
├── README.md

## How It Works

User enters transaction details in Streamlit UI
Streamlit sends data to FastAPI /predict endpoint
Data is scaled and processed
Isolation Forest detects anomalies
XGBoost predicts fraud if anomaly is detected
Result is returned to UI in real-time

## How to Run Locally
1. Clone repository
git clone https://github.com/your-username/financial-fraud-detection.git
cd financial-fraud-detection

2. Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

3. Install dependencies
pip install -r requirements.txt

4. Run FastAPI backend
uvicorn app:app --reload

5. Run Streamlit frontend
streamlit run streamlit_app.py

## Key Learnings
End-to-end ML system design
API development with FastAPI
Frontend integration using Streamlit
Model serialization using Joblib
Real-time inference pipelines
