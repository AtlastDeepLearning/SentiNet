import time
import random
import threading
import pandas as pd
import numpy as np
from ml.preprocess import predict_anomaly

class TrafficSimulator:
    def __init__(self):
        self.running = False
        self.traffic_log = []
        self.lock = threading.Lock()
        self.max_log_size = 100

    def start(self):
        if not self.running:
            self.running = True
            thread = threading.Thread(target=self._generate_traffic)
            thread.daemon = True
            thread.start()

    def stop(self):
        self.running = False

    def get_latest_traffic(self):
        with self.lock:
            return list(self.traffic_log)

    def _generate_traffic(self):
        while self.running:
            # Simulate a packet/flow
            is_attack = random.random() < 0.1 # 10% chance of attack
            
            if is_attack:
                data = {
                    'Destination Port': random.randint(1024, 65535),
                    'Flow Duration': np.random.normal(10000, 5000),
                    'Total Fwd Packets': np.random.poisson(50),
                    'Total Backward Packets': np.random.poisson(2),
                    'Total Length of Fwd Packets': np.random.normal(2000, 500),
                    'Total Length of Bwd Packets': np.random.normal(100, 20),
                    'Packet Length Mean': np.random.normal(100, 50)
                }
            else:
                data = {
                    'Destination Port': int(np.random.choice([80, 443, 8080, 22, 53])),
                    'Flow Duration': np.random.normal(1000, 200),
                    'Total Fwd Packets': np.random.poisson(5),
                    'Total Backward Packets': np.random.poisson(5),
                    'Total Length of Fwd Packets': np.random.normal(500, 100),
                    'Total Length of Bwd Packets': np.random.normal(500, 100),
                    'Packet Length Mean': np.random.normal(60, 10)
                }

            # Predict
            try:
                prediction = predict_anomaly(data) # 1 or -1
                label = 'ATTACK' if prediction == -1 else 'BENIGN'
            except Exception as e:
                print(f"Prediction error: {e}")
                label = 'UNKNOWN'

            # Add timestamp
            data['Timestamp'] = time.strftime("%H:%M:%S")
            data['Label'] = label
            
            # Store
            with self.lock:
                self.traffic_log.insert(0, data)
                if len(self.traffic_log) > self.max_log_size:
                    self.traffic_log.pop()
            
            time.sleep(1) # 1 packet per second

traffic_system = TrafficSimulator()
