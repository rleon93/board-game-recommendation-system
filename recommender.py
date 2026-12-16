import pandas as pd
from pathlib import Path
from sklearn.preprocessing import RobustScaler
from sklearn.neighbors import NearestNeighbors

# Locate the cleaned dataset
file_path = (
    Path(__file__).parent
    / "data"
    / "cleaned_boardgames.csv"
)

# Load the cleaned dataset
df = pd.read_csv(file_path)

print("Cleaned dataset size:", len(df))

# Select features for the KNN model
feature_columns = [
    "avg_time",
    "weight"
]

features = df[feature_columns]

# Verify essential recommendation attributes
assert df["game_id"].is_unique
assert (df["min_players"] > 0).all()
assert (df["max_players"] >= df["min_players"]).all()
assert (df["avg_time"] > 0).all()
assert df["weight"].between(1, 5).all()
assert df["avg_rating"].between(1, 10).all()

print("\nData quality checks passed!")

# Display original feature values
print("\n--- Original Features ---")
print(features.head())

# Initialize RobustScaler
scaler = RobustScaler()

# Scale the selected features
scaled_features = scaler.fit_transform(features)

# Convert scaled features into a DataFrame
scaled_df = pd.DataFrame(
    scaled_features,
    columns=feature_columns
)

# Display scaled feature values
print("\n--- Robust Scaled Features ---")
print(scaled_df.head())

# Verify scaled feature medians
print("\n--- Scaled Feature Medians ---")
print(scaled_df.median().round(6))

# Verify scaled feature interquartile ranges
print("\n--- Scaled Feature IQR ---")

scaled_iqr = (
    scaled_df.quantile(0.75)
    - scaled_df.quantile(0.25)
)

print(scaled_iqr.round(6))

print("\nFeature engineering completed successfully!")

# -----------------------------------------
# KNN Recommendation Algorithm
# -----------------------------------------

def recommend_games(
    players,
    max_time,
    complexity,
    k=5,
    category=None
):

    # Validate customer inputs
    if players < 1:
        raise ValueError("Player count must be positive.")

    if max_time <= 0:
        raise ValueError("Playing time must be positive.")

    if not 1 <= complexity <= 5:
        raise ValueError("Complexity must be between 1 and 5.")

    if k < 1:
        raise ValueError("Number of recommendations must be positive.")

    # Filter games based on customer requirements
    # and minimum quality standards
    filtered_df = df[
        (df["min_players"] <= players)
        & (df["max_players"] >= players)
        & (df["avg_time"] <= max_time)
        & (df["avg_rating"] >= 7.0)
    ].copy()

    # Apply optional category preference
    if category and category != "Any Category":

        selected_category = category.strip().casefold()

        category_mask = (
            filtered_df["category"]
            .fillna("")
            .apply(
                lambda value: selected_category in [
                    item.strip().casefold()
                    for item in value.split(",")
                ]
            )
        )

        filtered_df = filtered_df[category_mask].copy()

    # Handle cases where no games match
    if filtered_df.empty:
        return filtered_df

    # Select numerical features
    filtered_features = filtered_df[feature_columns]

    # Scale eligible games
    scaled_filtered_features = scaler.transform(
        filtered_features
    )

    # Create customer preference data
    customer_preferences = pd.DataFrame(
        [[max_time, complexity]],
        columns=feature_columns
    )

    # Scale customer preferences
    scaled_preferences = scaler.transform(
        customer_preferences
    )

    # Retrieve all eligible neighbors before ranking
    number_of_neighbors = len(filtered_df)

    # Initialize the KNN model
    knn_model = NearestNeighbors(
        n_neighbors=number_of_neighbors,
        metric="euclidean"
    )

    # Fit the model
    knn_model.fit(scaled_filtered_features)

    # Find the nearest board games
    distances, indices = knn_model.kneighbors(
        scaled_preferences
    )

    # Retrieve recommended games
    recommendations = filtered_df.iloc[
        indices[0]
    ].copy()

        # Add similarity distances
    recommendations["distance"] = distances[0]

    # Rank all eligible games by similarity and rating
    recommendations = recommendations.sort_values(
        by=["distance", "avg_rating", "game_id"],
        ascending=[True, False, True]
    )

    # Select the requested number of recommendations
    recommendations = recommendations.head(k)

    # Return recommendation results
    return recommendations[
        [
            "names",
            "min_players",
            "max_players",
            "avg_time",
            "weight",
            "avg_rating",
            "distance"
        ]
    ]