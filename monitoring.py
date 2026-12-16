
import pandas as pd
from pathlib import Path
from datetime import datetime
import logging
import sys
from contextlib import redirect_stdout



# -----------------------------------------
# Monitoring Configuration
# -----------------------------------------

BASELINE_DATASET_SIZE = 4956

BASELINE_FEATURE_MEANS = {
    "avg_time": 114.61,
    "weight": 2.35,
    "avg_rating": 6.97
}

DATASET_CHANGE_THRESHOLD = 0.10
FEATURE_DRIFT_THRESHOLD = 0.10
MINIMUM_PRECISION = 0.80

# -----------------------------------------
# Persistent Logging Configuration
# -----------------------------------------

LOG_DIRECTORY = Path(__file__).parent / "logs"

LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)

LOG_FILE = LOG_DIRECTORY / "monitoring.log"

logging.basicConfig(
    filename=LOG_FILE,
    filemode="a",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)


class MonitoringOutput:

    def __init__(self, terminal):
        self.terminal = terminal

    def write(self, message):
        self.terminal.write(message)

        if message.strip():
            logging.info(message.strip())

        return len(message)

    def flush(self):
        self.terminal.flush()


# -----------------------------------------
# Load Dataset
# -----------------------------------------

file_path = (
    Path(__file__).parent
    / "data"
    / "cleaned_boardgames.csv"
)

df = pd.read_csv(file_path)


# -----------------------------------------
# Model Monitoring
# -----------------------------------------

def monitor_model():

    alerts = []

    print("\n--- Model Monitoring Report ---")

    print(
        "Monitoring Date:",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    # -------------------------------------
    # Dataset Integrity
    # -------------------------------------

    print("\n--- Dataset Integrity ---")

    
    # Identify columns essential to recommendations
    critical_columns = [
        "game_id",
        "names",
        "min_players",
        "max_players",
        "avg_time",
        "weight",
        "avg_rating"
    ]

    # Calculate missing values
    missing_values = df.isnull().sum().sum()

    critical_missing_values = (
        df[critical_columns].isnull().sum().sum()
    )

    noncritical_missing_values = (
        missing_values - critical_missing_values
    )

    # Display missing values by column
    print("\n--- Missing Values by Column ---")

    missing_by_column = df.isnull().sum()

    print(missing_by_column[missing_by_column > 0])

    duplicate_ids = df["game_id"].duplicated().sum()

    invalid_records = (
        (df["min_players"] < 1)
        | (df["max_players"] < df["min_players"])
        | (df["avg_time"] <= 0)
        | (~df["weight"].between(1, 5))
        | (~df["avg_rating"].between(1, 10))
    ).sum()

    
    print("Total missing values:", missing_values)

    print(
        "Critical missing values:",
        critical_missing_values
    )

    print(
        "Noncritical missing values:",
        noncritical_missing_values
    )

    print("Duplicate game IDs:", duplicate_ids)
    print("Invalid records:", invalid_records)


    
    if critical_missing_values > 0:
        alerts.append(
            "Critical missing dataset values detected."
        )

    if noncritical_missing_values > 0:
        print(
            "Warning: Noncritical missing values detected."
        )


    if duplicate_ids > 0:
        alerts.append("Duplicate game IDs detected.")

    if invalid_records > 0:
        alerts.append("Invalid dataset records detected.")

    # -------------------------------------
    # Dataset Size Monitoring
    # -------------------------------------

    print("\n--- Dataset Size Monitoring ---")

    current_size = len(df)

    size_change = (
        abs(current_size - BASELINE_DATASET_SIZE)
        / BASELINE_DATASET_SIZE
    )

    print("Baseline dataset size:", BASELINE_DATASET_SIZE)
    print("Current dataset size:", current_size)
    print(f"Dataset size change: {size_change:.2%}")

    if size_change > DATASET_CHANGE_THRESHOLD:
        alerts.append("Significant dataset size change detected.")

    # -------------------------------------
    # Feature Drift Monitoring
    # -------------------------------------

    print("\n--- Feature Drift Monitoring ---")

    for feature, baseline_mean in BASELINE_FEATURE_MEANS.items():

        current_mean = df[feature].mean()

        drift = (
            abs(current_mean - baseline_mean)
            / baseline_mean
        )

        print(f"\nFeature: {feature}")
        print(f"Baseline mean: {baseline_mean:.2f}")
        print(f"Current mean: {current_mean:.2f}")
        print(f"Relative change: {drift:.2%}")

        if drift > FEATURE_DRIFT_THRESHOLD:
            alerts.append(
                f"Significant feature drift detected: {feature}"
            )

    # -------------------------------------
    # Model Performance Monitoring
    # -------------------------------------

    print("\n--- Model Performance Monitoring ---")

    
    if (
        critical_missing_values > 0
        or duplicate_ids > 0
        or invalid_records > 0
        or df.empty
    ):


        alerts.append(
            "Performance evaluation skipped due to dataset issues."
        )

        print("Performance evaluation skipped.")

    else:

        try:

            from evaluation import evaluate_model

            evaluation_df = evaluate_model()

            average_precision = evaluation_df[
                "Precision@5"
            ].mean()

            print(
                f"Current Average Precision@5: "
                f"{average_precision:.2%}"
            )

            print(
                f"Minimum Acceptable Precision@5: "
                f"{MINIMUM_PRECISION:.2%}"
            )

            if average_precision < MINIMUM_PRECISION:
                alerts.append(
                    "Model performance below acceptable threshold."
                )

        except Exception as error:

            alerts.append(
                f"Model evaluation failed: {error}"
            )

    # -------------------------------------
    # Maintenance Status
    # -------------------------------------

    print("\n--- Maintenance Status ---")

    if alerts:

        print("Status: MAINTENANCE REQUIRED")

        for alert in alerts:
            print("-", alert)

    else:

        print("Status: HEALTHY")
        print("No maintenance required.")

    print("\nModel monitoring completed successfully!")


# -----------------------------------------
# Execute Monitoring
# -----------------------------------------

if __name__ == "__main__":

    logging.info("=" * 60)
    logging.info("Monitoring execution started.")

    with redirect_stdout(MonitoringOutput(sys.stdout)):
        monitor_model()

    logging.info("Monitoring execution finished.")
    logging.info("=" * 60)
