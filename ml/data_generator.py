import pandas as pd
import numpy as np

def generate_synthetic_data(n_samples=10000):
    """
    Generates synthetic network flow data mimicking CICIDS2017 features.
    Features: Destination Port, Flow Duration, Total Fwd Packets, Total Backward Packets,
              Total Length of Fwd Packets, Total Length of Bwd Packets, Packet Length Mean
    """
    np.random.seed(42)

    # Normal Traffic (Benign) - 90%
    n_benign = int(n_samples * 0.9)
    benign_data = {
        'Destination Port': np.random.choice([80, 443, 8080, 22, 53], n_benign),
        'Flow Duration': np.random.normal(1000, 200, n_benign), # Short duration
        'Total Fwd Packets': np.random.poisson(5, n_benign),
        'Total Backward Packets': np.random.poisson(5, n_benign),
        'Total Length of Fwd Packets': np.random.normal(500, 100, n_benign),
        'Total Length of Bwd Packets': np.random.normal(500, 100, n_benign),
        'Packet Length Mean': np.random.normal(60, 10, n_benign),
        'Label': 'BENIGN'
    }

    # Anomalous Traffic (Attack) - 10%
    n_attack = n_samples - n_benign
    attack_data = {
        'Destination Port': np.random.randint(1024, 65535, n_attack), # Random high ports
        'Flow Duration': np.random.normal(10000, 5000, n_attack), # Long duration (e.g. DoS)
        'Total Fwd Packets': np.random.poisson(50, n_attack), # High packet count
        'Total Backward Packets': np.random.poisson(2, n_attack), # Low response
        'Total Length of Fwd Packets': np.random.normal(2000, 500, n_attack),
        'Total Length of Bwd Packets': np.random.normal(100, 20, n_attack),
        'Packet Length Mean': np.random.normal(100, 50, n_attack),
        'Label': 'ATTACK'
    }

    df_benign = pd.DataFrame(benign_data)
    df_attack = pd.DataFrame(attack_data)

    df = pd.concat([df_benign, df_attack], ignore_index=True)

    # Shuffle
    df = df.sample(frac=1).reset_index(drop=True)

    return df

if __name__ == "__main__":
    df = generate_synthetic_data()
    print(f"Generated {len(df)} samples.")
    print(df.head())
    df.to_csv('ml/synthetic_data.csv', index=False)
