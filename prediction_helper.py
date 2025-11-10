import joblib
import numpy as np
import pandas as pd

# Load model and scaler
MODEL_PATH = "best_stock_model_linear_regression.pkl"  # change if needed
SCALER_PATH = "linear_scaler.pkl"

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

def preprocess_input(open_price, high_price, low_price, volume, ma7, ma30):
    data = pd.DataFrame({
        "open": [open_price],
        "high": [high_price],
        "low": [low_price],
        "volume": [volume],
        "MA7": [ma7],
        "MA30": [ma30]
    })
    scaled = scaler.transform(data)
    return scaled

def predict_stock_price(open_price, high_price, low_price, volume, ma7, ma30):
    processed = preprocess_input(open_price, high_price, low_price, volume, ma7, ma30)
    pred = model.predict(processed)
    return float(pred[0])
