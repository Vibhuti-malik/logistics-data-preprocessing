import pandas as pd
from pathlib import Path

NUMERIC = ["distance_km", "delivery_time_hours", "package_weight_kg"]
CATEGORICAL = ["traffic_level", "weather", "vehicle_type", "delivery_status"]

def load_data():
    path = Path(__file__).resolve().parent.parent / "data" / "logistics_data.csv"
    return pd.read_csv(path)

def handle_missing_values(df):
    result = df.copy()
    for col in NUMERIC:
        result[col] = result[col].fillna(result[col].median())
    for col in CATEGORICAL:
        result[col] = result[col].fillna(result[col].mode()[0])
    return result

def cap_outliers_iqr(df):
    result = df.copy()
    for col in NUMERIC:
        q1 = result[col].quantile(0.25)
        q3 = result[col].quantile(0.75)
        iqr = q3 - q1
        lower = q1 - 1.5 * iqr
        upper = q3 + 1.5 * iqr
        result[col] = result[col].clip(lower, upper)
    return result

if __name__ == "__main__":
    df = load_data()
    print("Missing values before cleaning:\n", df.isnull().sum())
    cleaned = handle_missing_values(df)
    cleaned = cap_outliers_iqr(cleaned)
    output = Path(__file__).resolve().parent.parent / "data" / "cleaned_logistics_data.csv"
    cleaned.to_csv(output, index=False)
    print("\nCleaning completed.")
    print("Remaining missing values:", int(cleaned.isnull().sum().sum()))
    print("Saved to:", output)
