import pandas as pd
from pathlib import Path

# Locate the cleaned dataset
file_path = (
    Path(__file__).parent
    / "data"
    / "cleaned_boardgames.csv"
)

# Load the cleaned dataset
df = pd.read_csv(file_path)

# Define customer scenarios
test_cases = [
    ("Family Game Night", 4, 60, 2.0),
    ("Casual Two-Player Game", 2, 30, 1.5),
    ("Experienced Strategy Players", 4, 180, 4.0),
    ("Solo Player", 1, 60, 2.5),
    ("Large Party", 10, 45, 1.5)
]

analysis_results = []

for name, players, max_time, complexity in test_cases:

    # Filter by player count and playing time
    eligible_games = df[
        (df["min_players"] <= players)
        & (df["max_players"] >= players)
        & (df["avg_time"] <= max_time)
    ].copy()

    # Filter by preferred complexity
    complexity_matches = eligible_games[
        (eligible_games["weight"] - complexity).abs()
        <= 0.5
    ].copy()

    # Filter by minimum average rating
    relevant_games = complexity_matches[
        complexity_matches["avg_rating"] >= 7.0
    ].copy()

    # Calculate maximum possible Precision@5
    maximum_precision = min(
        len(relevant_games), 5
    ) / 5

    # Store analysis results
    analysis_results.append({
        "Test Scenario": name,
        "Eligible Games": len(eligible_games),
        "Complexity Matches": len(complexity_matches),
        "Relevant Games": len(relevant_games),
        "Maximum Precision@5": maximum_precision
    })

    # Display individual scenario results
    print("\n" + "=" * 60)
    print("Test Scenario:", name)
    print("Eligible games:", len(eligible_games))
    print("Complexity matches:", len(complexity_matches))
    print("Relevant games:", len(relevant_games))

    print("\n--- Highest-Rated Relevant Games ---")

    top_games = relevant_games.sort_values(
        by="avg_rating",
        ascending=False
    ).head(10)

    print(
        top_games[
            [
                "names",
                "min_players",
                "max_players",
                "avg_time",
                "weight",
                "avg_rating"
            ]
        ].to_string(index=False)
    )

# Create summary DataFrame
analysis_df = pd.DataFrame(analysis_results)

print("\n--- Relevance Analysis Summary ---")
print(analysis_df.to_string(index=False))

# Calculate theoretical maximum average precision
maximum_average = analysis_df[
    "Maximum Precision@5"
].mean()

print(
    f"\nMaximum Possible Average Precision@5: "
    f"{maximum_average:.2%}"
)

print("\nRelevance analysis completed successfully!")
