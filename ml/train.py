import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler
import joblib
import os

# Define feature columns to use for training
FEATURES = [
    'Destination Port', 'Flow Duration', 'Total Fwd Packets',
    'Total Backward Packets', 'Total Length of Fwd Packets',
    'Total Length of Bwd Packets', 'Packet Length Mean'
]

MODEL_PATH = 'ml/model.pkl'
SCALER_PATH = 'ml/scaler.pkl'

def train_model(data_path='ml/synthetic_data.csv'):
    if not os.path.exists(data_path):
        print("Data file not found. Run data_generator.py first.")
        return

    df = pd.read_csv(data_path)
    X = df[FEATURES]

    # Preprocessing
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # Train Isolation Forest
    # contamination is the expected proportion of outliers (anomalies) in the data set
    clf = IsolationForest(n_estimators=100, contamination=0.1, random_state=42)
    clf.fit(X_scaled)

    # Save artifacts
    joblib.dump(clf, MODEL_PATH)
    joblib.dump(scaler, SCALER_PATH)

    print(f"Model saved to {MODEL_PATH}")
    print(f"Scaler saved to {SCALER_PATH}")

    # Evaluate
    y_pred = clf.predict(X_scaled) # -1 for outlier, 1 for inlier
    # In our synthetic data, 'ATTACK' should be -1, 'BENIGN' should be 1
    # Let's see how well it did (basic check)
    df['pred'] = y_pred
    df['pred_label'] = df['pred'].apply(lambda x: 'BENIGN' if x == 1 else 'ATTACK')

    print("\nConfusion Matrix (approx):")
    print(pd.crosstab(df['Label'], df['pred_label']))

if __name__ == "__main__":
    train_model()
