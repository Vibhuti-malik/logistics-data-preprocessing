import pandas as pd
from pathlib import Path

def describe_collection_process():
    print("Simulated logistics data collection")
    print("Fields: distance, delivery time, package weight, traffic,")
    print("weather, vehicle type, and delivery status.")
    print("The dataset is synthetic and contains intentional quality issues.")

def load_raw_data():
    path = Path(__file__).resolve().parent.parent / "data" / "logistics_data.csv"
    return pd.read_csv(path)

if __name__ == "__main__":
    describe_collection_process()
    data = load_raw_data()
    print("\nShape:", data.shape)
    print("\nColumns:", list(data.columns))
    print("\nFirst five records:\n", data.head())
