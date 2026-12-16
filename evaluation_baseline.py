import pandas as pd
from recommender_baseline import recommend_games


# -----------------------------------------
# Precision@5 Evaluation
# -----------------------------------------

def calculate_precision_at_5(
    players,
    max_time,
    complexity
):

    # Generate five recommendations
    results = recommend_games(
        players=players,
        max_time=max_time,
        complexity=complexity,
        k=5
    ).copy()

    # Handle empty recommendations
    if results.empty:
        return 0.0, results

    # Determine recommendation relevance
    results["relevant"] = (
        (results["min_players"] <= players)
        & (results["max_players"] >= players)
        & (results["avg_time"] <= max_time)
        & (
            (results["weight"] - complexity).abs()
            <= 0.5
        )
        & (results["avg_rating"] >= 7.0)
    )

    # Count relevant recommendations
    relevant_count = results["relevant"].sum()

    # Calculate Precision@5
    precision = relevant_count / 5

    return precision, results


# -----------------------------------------
# Evaluate Customer Scenarios
# -----------------------------------------

def evaluate_model():

    test_cases = [
        ("Family Game Night", 4, 60, 2.0),
        ("Casual Two-Player Game", 2, 30, 1.5),
        ("Experienced Strategy Players", 4, 180, 4.0),
        ("Solo Player", 1, 60, 2.5),
        ("Large Party", 10, 45, 1.5)
    ]

    evaluation_results = []

    for name, players, max_time, complexity in test_cases:

        precision, results = calculate_precision_at_5(
            players,
            max_time,
            complexity
        )

        relevant_count = (
            int(results["relevant"].sum())
            if not results.empty
            else 0
        )

        evaluation_results.append({
            "Test Scenario": name,
            "Recommendations Returned": len(results),
            "Relevant Recommendations": relevant_count,
            "Precision@5": precision
        })

    return pd.DataFrame(evaluation_results)


# -----------------------------------------
# Display Evaluation Results
# -----------------------------------------

if __name__ == "__main__":

    evaluation_df = evaluate_model()

    print("\n--- Model Evaluation Results ---")

    print(evaluation_df.to_string(index=False))

    average_precision = evaluation_df[
        "Precision@5"
    ].mean()

    print(
        f"\nAverage Precision@5: "
        f"{average_precision:.2%}"
    )

    print("\nModel evaluation completed successfully!")
