import pandas as pd
from pathlib import Path

# Load the original dataset
file_path = Path(__file__).parent / "data" / "dataset_file.csv"
df = pd.read_csv(file_path)

# Display the original number of records
print("Original dataset size:", len(df))

# Check for duplicate game IDs
print("\n--- Duplicate Game IDs ---")
print(df["game_id"].duplicated().sum())

# Check for invalid player counts
print("\n--- Invalid Minimum Players ---")
print((df["min_players"] <= 0).sum())

print("\n--- Invalid Maximum Players ---")
print((df["max_players"] <= 0).sum())

# Check for inconsistent player ranges
print("\n--- Inconsistent Player Counts ---")
print((df["min_players"] > df["max_players"]).sum())

# Check for invalid playing times
print("\n--- Invalid Playing Times ---")
print((df["avg_time"] <= 0).sum())

# Check for invalid complexity ratings
print("\n--- Invalid Complexity Ratings ---")
print(((df["weight"] < 1) | (df["weight"] > 5)).sum())

# Check for invalid average ratings
print("\n--- Invalid Average Ratings ---")
print(((df["avg_rating"] < 1) | (df["avg_rating"] > 10)).sum())

# Investigate games with unusually high player counts
print("\n--- Games Supporting Over 20 Players ---")
print(df.loc[df["max_players"] > 20,
             ["names", "min_players", "max_players"]].to_string(index=False))

# -----------------------------------------
# Data Cleaning
# -----------------------------------------

print("\n--- Data Cleaning ---")

# Create a copy of the original dataset
cleaned_df = df.copy()

# Remove duplicate game IDs
cleaned_df = cleaned_df.drop_duplicates(
    subset=["game_id"]
)

# Remove invalid minimum player counts
cleaned_df = cleaned_df[
    cleaned_df["min_players"] > 0
]

# Remove invalid maximum player counts
cleaned_df = cleaned_df[
    cleaned_df["max_players"] > 0
]

# Remove inconsistent player ranges
cleaned_df = cleaned_df[
    cleaned_df["min_players"] <= cleaned_df["max_players"]
]

# Remove invalid average playing times
cleaned_df = cleaned_df[
    cleaned_df["avg_time"] > 0
]

# Remove invalid complexity ratings
cleaned_df = cleaned_df[
    cleaned_df["weight"].between(1, 5)
]

# Remove invalid average ratings
cleaned_df = cleaned_df[
    cleaned_df["avg_rating"].between(1, 10)
]

# Replace missing image URLs with empty strings
cleaned_df["image_url"] = cleaned_df["image_url"].fillna("")

# Reset the row index
cleaned_df = cleaned_df.reset_index(drop=True)

# Display cleaning results
print("Original records:", len(df))
print("Cleaned records:", len(cleaned_df))
print("Records removed:", len(df) - len(cleaned_df))

# Calculate percentage of records retained
retention_rate = (len(cleaned_df) / len(df)) * 100

print(f"Records retained: {retention_rate:.2f}%")

# Save the cleaned dataset
output_path = (
    Path(__file__).parent
    / "data"
    / "cleaned_boardgames.csv"
)

cleaned_df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("File location:", output_path)
