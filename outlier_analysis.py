import pandas as pd
from pathlib import Path

# Locate the cleaned dataset
file_path = (
    Path(__file__).parent
    / "data"
    / "cleaned_boardgames.csv"
)

# Load the dataset
df = pd.read_csv(file_path)

# Display playing time statistics
print("\n--- Playing Time Statistics ---")

print(df["avg_time"].describe())

# Identify the 20 longest board games
print("\n--- Top 20 Longest Board Games ---")

longest_games = df.nlargest(20, "avg_time")

print(
    longest_games[
        [
            "names",
            "avg_time",
            "min_time",
            "max_time",
            "weight",
            "avg_rating"
        ]
    ].to_string(index=False)
)

# Count games exceeding selected time limits
print("\n--- Playing Time Thresholds ---")

thresholds = [300, 600, 1440, 10000]

for threshold in thresholds:

    count = (df["avg_time"] > threshold).sum()

    percentage = (count / len(df)) * 100

    print(
        f"Games exceeding {threshold} minutes: "
        f"{count} ({percentage:.2f}%)"
    )

# Compare playing time statistics
typical_games = df[df["avg_time"] <= 300]

print("\n--- Full Dataset Statistics ---")

print("Mean:", df["avg_time"].mean())
print("Standard deviation:", df["avg_time"].std())

print("\n--- Games Up to 300 Minutes ---")

print("Mean:", typical_games["avg_time"].mean())
print(
    "Standard deviation:",
    typical_games["avg_time"].std()
)

print("\nOutlier analysis completed successfully!")
