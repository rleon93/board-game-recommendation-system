import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

from recommender import recommend_games

from visualizations import (
    create_bar_chart,
    create_histogram,
    create_scatter_plot,
    create_category_chart
)

# -----------------------------------------
# Application Configuration
# -----------------------------------------

st.set_page_config(
    page_title="Board Game Recommendation System",
    page_icon="🎲",
    layout="wide"
)

# -----------------------------------------
# Load Dataset
# -----------------------------------------

@st.cache_data
def load_data():

    file_path = (
        Path(__file__).parent
        / "data"
        / "cleaned_boardgames.csv"
    )

    return pd.read_csv(file_path)


df = load_data()

# -----------------------------------------
# Dashboard Header
# -----------------------------------------

st.title("🎲 Board Game Recommendation System")

st.write(
    "Discover board games based on your preferred number of players, playing time, complexity, and game category."
)

# -----------------------------------------
# Dashboard Metrics
# -----------------------------------------

col1, col2, col3 = st.columns(3)

col1.metric("Available Board Games", f"{len(df):,}")

col2.metric(
    "Average User Rating",
    f"{df['avg_rating'].mean():.2f}"
)

col3.metric("Machine Learning Algorithm", "KNN")

st.divider()

# -----------------------------------------
# Sidebar Customer Preferences
# -----------------------------------------

st.sidebar.header("Customer Preferences")

players = st.sidebar.number_input(
    "Number of Players",
    min_value=1,
    max_value=200,
    value=4,
    step=1
)

max_time = st.sidebar.slider(
    "Maximum Average Playing Time (Minutes)",
    min_value=15,
    max_value=300,
    value=60,
    step=15
)

complexity = st.sidebar.slider(
    "Preferred Game Complexity",
    min_value=1.0,
    max_value=5.0,
    value=2.0,
    step=0.1
)

st.sidebar.caption(
    "1 = Easy, 3 = Moderate, 5 = Complex"
)

# Generate available board game categories
available_categories = (
    df["category"]
    .dropna()
    .str.split(",")
    .explode()
    .str.strip()
)

category_options = ["Any Category"] + sorted(
    available_categories[
        available_categories != ""
    ].unique().tolist()
)

category = st.sidebar.selectbox(
    "Preferred Game Category",
    options=category_options,
    index=0
)

st.sidebar.caption(
    "Select a category or choose Any Category."
)

k = st.sidebar.selectbox(
    "Number of Recommendations",
    options=[5, 10, 15],
    index=0
)

# -----------------------------------------
# Dashboard Tabs
# -----------------------------------------

recommendation_tab, exploration_tab, summary_tab = st.tabs(
    [
        "Recommendations",
        "Data Visualizations",
        "Dataset Summary"
    ]
)

# -----------------------------------------
# Recommendation Interface
# -----------------------------------------

with recommendation_tab:

    st.header("Personalized Recommendations")

    st.write(
        "Select your preferences in the sidebar "
        "and generate board game recommendations."
    )

    if st.button(
        "Find Recommended Board Games",
        type="primary"
    ):

        try:

            results = recommend_games(
                players=players,
                max_time=max_time,
                complexity=complexity,
                k=k,
                category=category
            )

            if results.empty:

                st.warning(
                    "No matching board games were found. "
                    "Try adjusting your preferences."
                )

            else:

                st.success(
                    f"Found {len(results)} matching board games."
                )

                display_results = results.rename(
                    columns={
                        "names": "Board Game",
                        "min_players": "Minimum Players",
                        "max_players": "Maximum Players",
                        "avg_time": "Playing Time (Minutes)",
                        "weight": "Complexity",
                        "avg_rating": "Average Rating",
                        "distance": "Similarity Distance"
                    }
                )

                st.dataframe(
                    display_results.round(4),
                    hide_index=True
                )

                st.caption(
                    "A smaller similarity distance indicates "
                    "a closer match to your preferences."
                )

                st.download_button(
                    label="Download Recommendations",
                    data=display_results.to_csv(index=False),
                    file_name="recommendations.csv",
                    mime="text/csv"
                )

        except ValueError as error:

            st.error(str(error))

# -----------------------------------------
# Data Visualizations
# -----------------------------------------

with exploration_tab:

    st.header("Board Game Data Exploration")

    st.subheader("1. Highest-Rated Board Games")

    fig = create_bar_chart(df)
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("2. Playing Time Distribution")

    fig = create_histogram(df)
    st.pyplot(fig)
    plt.close(fig)

    excluded_games = (df["avg_time"] > 300).sum()

    st.caption(
        f"{excluded_games} games with average playing "
        "times above 300 minutes are excluded from "
        "this histogram only."
    )

    st.subheader("3. Complexity vs. Average Rating")

    fig = create_scatter_plot(df)
    st.pyplot(fig)
    plt.close(fig)

    st.subheader("4. Board Game Category Distribution")

    fig = create_category_chart(df)
    st.pyplot(fig)
    plt.close(fig)

    st.caption(
        "The ten most common board game categories "
        "are displayed. A board game may belong "
        "to multiple categories."
    )

# -----------------------------------------
# Dataset Summary
# -----------------------------------------

with summary_tab:

    st.header("Dataset Summary")

    st.write("Data Source: BoardGameGeek data from Kaggle")

    st.markdown(
        "[View Original Dataset]"
        "(https://www.kaggle.com/datasets/"
        "mrpantherson/board-game-data)"
    )

    st.write("Total Records:", len(df))
    st.write("Total Attributes:", len(df.columns))

    st.subheader("Descriptive Statistics")

    st.dataframe(
        df[
            [
                "min_players",
                "max_players",
                "avg_time",
                "weight",
                "avg_rating"
            ]
        ].describe().round(2)
    )

    st.subheader("Search Board Game Dataset")

    search = st.text_input("Enter a board game name")

    if search:

        filtered_data = df[
            df["names"].str.contains(
                search,
                case=False,
                regex=False,
                na=False
            )
        ]

    else:

        filtered_data = df

    st.write(f"Matching records: {len(filtered_data):,}")

    st.dataframe(
        filtered_data[
            [
                "names",
                "min_players",
                "max_players",
                "avg_time",
                "weight",
                "avg_rating"
            ]
        ],
        hide_index=True
    )

st.divider()

st.caption(
    "Board Game Recommendation System | C964 Capstone"
)
