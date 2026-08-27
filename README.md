# Logistics Data Collection, Cleaning and Preprocessing

## Week 2 Task
This project demonstrates a logistics data-preprocessing pipeline covering data collection simulation, missing-value handling, outlier detection, and numerical normalization using Python.

## Objectives
- Simulate collection of logistics delivery records.
- Identify and handle missing values.
- Detect numerical outliers using the IQR method.
- Impute missing numerical values with the median and categorical values with the mode.
- Cap extreme numerical values using IQR bounds.
- Normalize numerical variables using Min-Max scaling.
- Produce a cleaned dataset suitable for further analysis.

## Dataset
`data/logistics_data.csv` is a synthetic dataset of 60 logistics delivery records. It contains distance, delivery time, package weight, traffic, weather, vehicle type, and delivery status. Missing values and extreme observations are intentionally included to demonstrate data-quality techniques.

The structure is based on common fields found in publicly available logistics/e-commerce datasets; all values in this repository are synthetic and contain no real customer information.

## Methodology
**Missing values:** Numerical values are filled with the median because it is less affected by extreme observations. Categorical values are filled with the most frequent category (mode).

**Outliers:** The Interquartile Range (IQR) rule identifies values below Q1 − 1.5×IQR or above Q3 + 1.5×IQR. Extreme values are capped rather than deleted so records are retained.

**Normalization:** Min-Max scaling converts selected numerical variables to the 0–1 range, making differently scaled variables easier to compare.

## Run
```bash
pip install -r requirements.txt
python src/data_collection.py
python src/data_cleaning.py
python src/preprocessing.py
```

The processed dataset is saved as `data/cleaned_logistics_data.csv`.

## Reflection
Reliable logistics analytics depends on reliable data. Missing values can affect calculations, while extreme observations can distort averages and models. Systematic preprocessing improves consistency and makes the data more suitable for downstream analysis and decision-making.
