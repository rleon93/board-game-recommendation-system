from recommender import recommend_games

# Define customer test cases
test_cases = [
    ("Family Game Night", 4, 60, 2.0),
    ("Casual Two-Player Game", 2, 30, 1.5),
    ("Experienced Strategy Players", 4, 180, 4.0),
    ("Solo Player", 1, 60, 2.5),
    ("Large Party", 10, 45, 1.5)
]

# Test each customer scenario
for name, players, max_time, complexity in test_cases:

    print("\n" + "=" * 60)
    print("Test Case:", name)
    print("Players:", players)
    print("Maximum Playing Time:", max_time)
    print("Preferred Complexity:", complexity)

    results = recommend_games(
        players=players,
        max_time=max_time,
        complexity=complexity,
        k=5
    )

    if results.empty:
        print("No matching games found.")
        print("Test Result: REVIEW REQUIRED")

    else:
        print(results.to_string(index=False))

        # Verify recommendation requirements
        assert len(results) <= 5
        assert (results["min_players"] <= players).all()
        assert (results["max_players"] >= players).all()
        assert (results["avg_time"] <= max_time).all()
        assert (results["distance"] >= 0).all()
        assert results["distance"].is_monotonic_increasing

        print("\nTest Result: PASSED")


# Test when no games match
print("\n--- No Matching Games Test ---")

results = recommend_games(
    players=1000,
    max_time=1,
    complexity=2.0
)

assert results.empty

print("No matching games handled successfully.")
print("Test Result: PASSED")


# Test invalid customer input
print("\n--- Invalid Input Test ---")

try:
    recommend_games(
        players=0,
        max_time=60,
        complexity=2.0
    )

except ValueError as error:
    print("Invalid input rejected:", error)
    print("Test Result: PASSED")

else:
    raise AssertionError("Invalid input was accepted.")

print("\nAll automated assertions passed.")
