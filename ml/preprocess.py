import joblib
import pandas as pd
import numpy as np
import os

SCALER_PATH = os.path.join(os.path.dirname(__file__), 'scaler.pkl')
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'model.pkl')

_scaler = None
_model = None

def load_artifacts():
    global _scaler, _model
    if _scaler is None:
        if os.path.exists(SCALER_PATH):
            _scaler = joblib.load(SCALER_PATH)
    if _model is None:
        if os.path.exists(MODEL_PATH):
            _model = joblib.load(MODEL_PATH)
    return _scaler, _model

def preprocess_packet_features(features_dict):
    """
    Takes a dictionary of features (single packet/flow) and returns a scaled array
    ready for prediction.
    Expected keys: 'Destination Port', 'Flow Duration', etc.
    """
    scaler, _ = load_artifacts()
    if scaler is None:
        raise FileNotFoundError("Scaler artifact not found. Train the model first.")

    # Convert dictionary to DataFrame (to handle column names correctly)
    df = pd.DataFrame([features_dict])
    
    # Scale
    X_scaled = scaler.transform(df)
    return X_scaled

def predict_anomaly(features_dict):
    """
    Returns 1 for Benign, -1 for Anomaly.
    """
    scaler, model = load_artifacts()
    if model is None:
        raise FileNotFoundError("Model artifact not found. Train the model first.")
    
    X_scaled = preprocess_packet_features(features_dict)
    prediction = model.predict(X_scaled)[0]
    return prediction
