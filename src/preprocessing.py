import pandas as pd
from pathlib import Path
from sklearn.preprocessing import MinMaxScaler

NUMERIC = ["distance_km", "delivery_time_hours", "package_weight_kg"]

def normalize_numeric_columns(df):
    result = df.copy()
    scaler = MinMaxScaler()
    result[NUMERIC] = scaler.fit_transform(result[NUMERIC])
    return result

if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent / "data" / "cleaned_logistics_data.csv"
    df = pd.read_csv(path)
    processed = normalize_numeric_columns(df)
    processed.to_csv(path, index=False)
    print("Min-Max normalization completed.")
    print(processed[NUMERIC].head())
