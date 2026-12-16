import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# -----------------------------------------
# Visualization 1: Bar Chart
# -----------------------------------------

def create_bar_chart(df):

    top_games = df.nlargest(10, "avg_rating")

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.barh(
        top_games["names"],
        top_games["avg_rating"],
        color="steelblue"
    )

    ax.invert_yaxis()

    ax.set_title("Top 10 Highest-Rated Board Games")
    ax.set_xlabel("Average User Rating")
    ax.set_ylabel("Board Game")
    ax.set_xlim(0, 10)

    fig.tight_layout()

    return fig


# -----------------------------------------
# Visualization 2: Histogram
# -----------------------------------------

def create_histogram(df):

    fig, ax = plt.subplots(figsize=(10, 6))

    # Focus on games lasting up to 300 minutes
    playing_times = df.loc[
        df["avg_time"] <= 300,
        "avg_time"
    ]

    ax.hist(
        playing_times,
        bins=20,
        color="seagreen",
        edgecolor="black"
    )

    ax.set_title(
        "Distribution of Average Playing Times (Up to 300 Minutes)"
    )
    ax.set_xlabel("Playing Time (Minutes)")
    ax.set_ylabel("Number of Board Games")

    fig.tight_layout()

    return fig


# -----------------------------------------
# Visualization 3: Scatter Plot
# -----------------------------------------

def create_scatter_plot(df):

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(
        df["weight"],
        df["avg_rating"],
        alpha=0.4,
        color="royalblue"
    )

    ax.set_title("Board Game Complexity vs. Average Rating")
    ax.set_xlabel("Game Complexity (1-5)")
    ax.set_ylabel("Average User Rating (1-10)")

    ax.set_xlim(1, 5)
    ax.set_ylim(1, 10)

    ax.grid(alpha=0.2)

    fig.tight_layout()

    return fig

# -----------------------------------------
# Visualization 4: Category Distribution
# -----------------------------------------

def create_category_chart(df):

    # Separate individual board game categories
    categories = (
        df["category"]
        .dropna()
        .str.split(",")
        .explode()
        .str.strip()
    )

    # Remove empty category values
    categories = categories[categories != ""]

    # Count the 10 most common categories
    category_counts = categories.value_counts().head(10)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.barh(
        category_counts.index,
        category_counts.values,
        color="darkorange"
    )

    ax.invert_yaxis()

    ax.set_title("Top 10 Most Common Board Game Categories")
    ax.set_xlabel("Number of Board Games")
    ax.set_ylabel("Board Game Category")

    fig.tight_layout()

    return fig

# -----------------------------------------
# Test and Save Visualizations
# -----------------------------------------

if __name__ == "__main__":

    project_path = Path(__file__).parent

    file_path = (
        project_path / "data" / "cleaned_boardgames.csv"
    )

    df = pd.read_csv(file_path)

    # Create a folder for saved visualizations
    output_folder = project_path / "charts"
    output_folder.mkdir(exist_ok=True)

    # Generate the four visualizations
    bar_chart = create_bar_chart(df)
    histogram = create_histogram(df)
    scatter_plot = create_scatter_plot(df)
    category_chart = create_category_chart(df)

    # Save the visualizations
    bar_chart.savefig(
        output_folder / "bar_chart.png",
        dpi=150,
        bbox_inches="tight"
    )

    histogram.savefig(
        output_folder / "histogram.png",
        dpi=150,
        bbox_inches="tight"
    )

    scatter_plot.savefig(
        output_folder / "scatter_plot.png",
        dpi=150,
        bbox_inches="tight"
    )

    category_chart.savefig(
        output_folder / "category_chart.png",
        dpi=150,
        bbox_inches="tight"
    )

    print("Bar chart created successfully!")
    print("Histogram created successfully!")
    print("Scatter plot created successfully!")
    print("Category chart created successfully!")

    print(
        "Games excluded from histogram:",
        (df["avg_time"] > 300).sum()
    )

    print("\nAll visualizations saved successfully!")

    # Display the visualizations
    plt.show()