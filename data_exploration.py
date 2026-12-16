import pandas as pd
from pathlib import Path

# Locate and load the dataset
file_path = Path(__file__).parent / "data" / "dataset_file.csv"
df = pd.read_csv(file_path)

# Display the first five records
print("\n--- First Five Records ---")
print(df.head())

# Display dataset dimensions
print("\n--- Dataset Shape ---")
print(df.shape)

# Display column names
print("\n--- Column Names ---")
print(df.columns.tolist())

# Display data types
print("\n--- Data Types ---")
print(df.dtypes)

# Identify missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())

# Identify duplicate records
print("\n--- Duplicate Records ---")
print(df.duplicated().sum())

# Display descriptive statistics
print("\n--- Descriptive Statistics ---")
print(df.describe())
