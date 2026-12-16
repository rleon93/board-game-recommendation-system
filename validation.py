import pandas as pd
from evaluation import calculate_precision_at_5


# -----------------------------------------
# Additional Customer Scenario Validation
# -----------------------------------------

def validate_model():

    validation_cases = [
        ("Beginner Couple", 2, 20, 1.0),
        ("Casual Family", 5, 45, 1.8),
        ("Strategy Game Group", 3, 120, 3.5),
        ("Quick Solo Game", 1, 30, 2.0),
        ("Large Social Gathering", 12, 60, 1.5),
        ("Advanced Two-Player Game", 2, 180, 4.5),
        ("Short Lunch Break", 4, 15, 1.5),
        ("Moderate Game Night", 6, 90, 2.5),
        ("Extended Strategy Session", 4, 240, 4.5),
        ("Small Party Game", 8, 30, 2.0)
    ]

    validation_results = []

    for name, players, max_time, complexity in validation_cases:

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

        validation_results.append({
            "Test Scenario": name,
            "Players": players,
            "Max Time": max_time,
            "Complexity": complexity,
            "Recommendations Returned": len(results),
            "Relevant Recommendations": relevant_count,
            "Precision@5": precision
        })

    return pd.DataFrame(validation_results)


# -----------------------------------------
# Display Validation Results
# -----------------------------------------

if __name__ == "__main__":

    validation_df = validate_model()

    print("\n--- Additional Model Validation ---")

    print(validation_df.to_string(index=False))

    average_precision = validation_df[
        "Precision@5"
    ].mean()

    total_recommendations = validation_df[
        "Recommendations Returned"
    ].sum()

    total_relevant = validation_df[
        "Relevant Recommendations"
    ].sum()

    print(
        f"\nTotal Recommendations: "
        f"{total_recommendations}"
    )

    print(
        f"Total Relevant Recommendations: "
        f"{total_relevant}"
    )

    print(
        f"Average Validation Precision@5: "
        f"{average_precision:.2%}"
    )

    print("\nModel validation completed successfully!")
