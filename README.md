# Board Game Recommendation System

## 1. Project Overview

The Board Game Recommendation System is a machine learning
application developed for the WGU C964 Computer Science Capstone.

The application helps customers identify board games that match
their preferences for player count, maximum playing time,
game complexity, and preferred game category.

The system uses a content-based recommendation approach with
the K-Nearest Neighbors (KNN) algorithm and an interactive
Streamlit interface.

Customers can select a specific board game category or choose
Any Category to receive recommendations without category
restrictions.

The application also provides descriptive statistics, interactive
dataset exploration, downloadable recommendations, and four
data visualizations across three distinct visualization types.

## 2. Business Problem

Selecting a board game from thousands of available products
can be time-consuming and difficult.

Customers may struggle to identify games that accommodate
their group size, available playing time, preferred
complexity level, and preferred game category.

This application addresses the problem by generating
personalized board game recommendations based on customer
preferences and available game attributes.

The intended users include families, casual board game
players, board game enthusiasts, and customers who
experience difficulty selecting suitable board games
in a retail environment.

The recommendation system is designed to simplify the
decision-making process, reduce the time spent searching
for suitable board games, and improve the overall
customer experience.

## 3. Application Features

- Interactive customer preference controls
- Personalized board game recommendations
- Player count and playing time filtering
- Complexity-based similarity matching
- Optional board game category filtering
- Dynamically generated category selection options
- Game rating consideration
- Configurable number of recommendations
- Interactive recommendation results
- Downloadable CSV recommendations
- User-friendly warnings when no matching games exist
- Support for fewer recommendations when eligible games
  are limited
- Interactive board game dataset search
- Descriptive statistics and dataset summary
- Four data visualizations across three visualization types:
  - Bar chart of the top 10 highest-rated board games
  - Histogram of average playing times
  - Scatter plot of game complexity versus average rating
  - Bar chart of the top 10 most common board game categories
- Automated functional testing
- Manual category functionality and edge case testing
- Model performance evaluation
- Dataset integrity and feature drift monitoring
- Persistent monitoring logs

## 4. Dataset

The cleaned dataset contains 4,956 board game records
and 20 attributes.

### Key Dataset Attributes

| Attribute | Description |
|---|---|
| game_id | Unique board game identifier |
| names | Board game name |
| min_players | Minimum supported players |
| max_players | Maximum supported players |
| avg_time | Average playing time in minutes |
| weight | Game complexity on a scale of 1 to 5 |
| avg_rating | Average user rating |
| category | Board game category or categories |

The cleaned dataset is located at:

`data/cleaned_boardgames.csv`

### Data Preparation

The dataset undergoes preprocessing, cleaning, validation,
and feature engineering before being used by the
recommendation system.

The numerical features avg_time and weight are transformed
using RobustScaler to reduce the influence of extreme
values on similarity calculations.

The category attribute contains one or more comma-separated
board game categories.

Category values are separated and processed to generate
the available category selection options and the category
distribution visualization.

Customers can select a specific category to restrict
recommendations or select Any Category to receive
recommendations without category restrictions.

The cleaned dataset was verified to contain no missing
category values.

### Dataset Source and Attribution

The original board game dataset was obtained from Kaggle.
The dataset contains board game information collected
from BoardGameGeek (BGG).

- **Dataset Title:** Board Game Data
- **Dataset Uploader:** mrpantherson
- **Distribution Platform:** Kaggle
- **Original Data Provider:** BoardGameGeek (BGG)
- **License Listed on Kaggle:** CC0: Public Domain
- **Dataset Source:** https://www.kaggle.com/datasets/mrpantherson/board-game-data
- **Original Data Provider Website:** https://boardgamegeek.com/

The original dataset is stored locally at:

`data/dataset_file.csv`

The dataset was cleaned and preprocessed to improve data
quality and prepare the relevant attributes for the
recommendation system.

The dataset is used for educational and academic purposes
as part of the WGU C964 Computer Science Capstone.


## 5. Machine Learning Algorithm

The application uses a content-based recommendation approach
with the K-Nearest Neighbors (KNN) algorithm implemented
using scikit-learn's NearestNeighbors class.

RobustScaler is used to scale playing time and complexity
features while reducing the influence of extreme values.

Euclidean distance measures the similarity between customer
preferences and eligible board games.

### Recommendation Process

The recommendation system performs the following steps:

1. Validates customer preference inputs.
2. Filters board games based on supported player count.
3. Filters board games based on maximum average playing time.
4. Retains only board games with an average rating  of at least 7.0.
5. Applies category filtering when a specific board game
   category is selected.
6. Uses scaled playing time and complexity features to
   calculate KNN similarity distances.
7. Ranks eligible board games by similarity distance,
   followed by average rating in descending order and
   game identifier in ascending order.
8. Returns up to the requested number of recommendations.

When Any Category is selected, category filtering is
bypassed.

Category filtering restricts the eligible recommendation
candidates without changing the numerical features used
by the KNN algorithm.

Smaller similarity distances indicate closer matches to
the customer's numerical preferences.

If fewer eligible board games exist than the requested
number of recommendations, the system returns only the
available eligible games.

If no eligible board games exist, the application displays
a user-friendly warning message.

This recommendation approach provides prescriptive
analytics by suggesting board games that satisfy customer
requirements and support purchasing decisions.

## 6. System Requirements

The application was developed and tested on Windows using
Python 3.14.6.

Required Python packages:

| Package | Tested Version |
|---|---|
| pandas | 3.1.2 |
| numpy | 2.5.5 |
| scikit-learn | 1.9.1 |
| matplotlib | 3.11.2 |
| streamlit | 1.67.0 |

Dependencies are documented in `requirements.txt`.

## 7. Installation Instructions

Open a terminal in the main project directory.

Create a Python virtual environment:

```powershell
python -m venv .venv
```

Install the required dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Verify dependency compatibility:

```powershell
.\.venv\Scripts\python.exe -m pip check
```

Expected result:

```text
No broken requirements found.
```

## 8. Launching the Application

Run the following command from the project directory:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.address 127.0.0.1 --server.port 8501
```

Open the application in a web browser:

http://127.0.0.1:8501

### Generating Recommendations

Select the desired customer preferences in the sidebar:

- Number of players
- Maximum average playing time
- Preferred game complexity
- Preferred board game category
- Number of recommendations

Select Any Category to receive recommendations without
category restrictions, or select a specific category
to restrict the eligible board games.

Click Find Recommended Board Games to generate
personalized recommendations.

The recommendation results display board game names,
supported player counts, average playing times,
complexity levels, average ratings, and similarity
distances.

Customers can download their recommendation results
as a CSV file.

If fewer eligible games exist than requested, the
application displays the available recommendations.

If no eligible games exist, the application displays
a warning and allows customers to adjust their preferences.

### Dashboard Navigation

The application provides three dashboard tabs:

- Recommendations: Generate and download personalized
  board game recommendations.
- Data Visualizations: Explore four charts representing
  board game ratings, playing times, complexity, and
  category distribution.
- Dataset Summary: Explore descriptive statistics and
  search the board game dataset.

### Stopping the Application

To stop the application, press Ctrl+C in the terminal.

## 9. Automated Testing

Run the automated recommendation tests:

```powershell
.\.venv\Scripts\python.exe test_recommender.py
```

The following scenarios were tested successfully:

- Family Game Night
- Casual Two-Player Game
- Experienced Strategy Players
- Solo Player
- Large Party
- No Matching Games
- Invalid Input

All automated assertions passed.

## 10. Model Evaluation

Four stages of recommendation model development were
evaluated using identical customer preference scenarios
and relevance criteria.

Run the following commands from the main project directory
to reproduce the evaluation results for each model.

### Baseline Model (StandardScaler)

```powershell
.\.venv\Scripts\python.exe evaluation_baseline.py
```

Expected Average Precision@5: 56.00%

### Robust Scaling Model

```powershell
.\.venv\Scripts\python.exe evaluation_robust.py
```

Expected Average Precision@5: 56.00%

### Improved Ranking Model

```powershell
.\.venv\Scripts\python.exe evaluation_ranked.py
```

Expected Average Precision@5: 60.00%

### Final Recommendation Model

```powershell
.\.venv\Scripts\python.exe evaluation.py
```

Expected Average Precision@5: 100.00%

All four documented model evaluation results were
successfully reproduced using the cleaned dataset
containing 4,956 board game records.

Precision@5 was used to evaluate recommendation relevance.

A recommendation is considered relevant when it satisfies:

- Customer player count requirements
- Maximum average playing time
- Complexity within 0.5 of the preferred complexity
- Average game rating of at least 7.0

### Model Improvement Results

| Model Version | Average Precision@5 |
|---|---:|
| Baseline model | 56% |
| Robust scaling model | 56% |
| Improved ranking model | 60% |
| Final recommendation model | 100% |

### Final Evaluation Results

| Test Scenario | Relevant Games | Precision@5 |
|---|---:|---:|
| Family Game Night | 5/5 | 100% |
| Casual Two-Player Game | 5/5 | 100% |
| Experienced Strategy Players | 5/5 | 100% |
| Solo Player | 5/5 | 100% |
| Large Party | 5/5 | 100% |
| Average | 25/25 | 100% |

### Post-Category Implementation Regression Evaluation

Following the implementation of optional board game
category filtering, the final recommendation model
was reevaluated using the original five customer
preference scenarios.

The regression evaluation confirmed that the addition
of category filtering did not reduce recommendation
performance for the original evaluation scenarios.

| Evaluation Metric | Before Category Filtering | After Category Filtering |
|---|---:|---:|
| Evaluation scenarios | 5 | 5 |
| Total recommendations | 25 | 25 |
| Relevant recommendations | 25 | 25 |
| Average Precision@5 | 100% | 100% |

The original evaluation scenarios were executed without
category restrictions to verify backward compatibility.

These results demonstrate that the original recommendation
performance was preserved for the tested scenarios.

Category-specific functionality was evaluated separately
through manual backend and dashboard testing.

The reported Precision@5 results apply to the defined
relevance criteria and tested scenarios and do not
establish universal recommendation accuracy.

## 11. Additional Model Validation

Run the additional validation scenarios:

```powershell
.\.venv\Scripts\python.exe validation.py
```

Additional validation included ten customer preference
scenarios covering different player counts, playing times,
and complexity levels.

Results:

- Total validation scenarios: 10
- Total recommendations: 50
- Relevant recommendations: 50
- Average validation Precision@5: 100%

These results demonstrate satisfaction of the defined
relevance criteria for the tested scenarios.

They do not establish universal recommendation accuracy
or guarantee customer satisfaction.

### Category Filtering Functional Validation

Additional manual functional testing was performed
following the implementation of optional board game
category filtering.

Testing was conducted through direct Python backend
execution and the Streamlit application interface.

The following scenarios were successfully validated:

| Test Scenario | Expected Result | Actual Result | Status |
|---|---|---|---|
| Fantasy category | Return five matching games | Five matching games returned | PASS |
| Trivia category | Return fewer than five eligible games | Two matching games returned | PASS |
| Nonexistent category | Return an empty result | Zero games returned | PASS |
| No matching dashboard preferences | Display a warning message | Warning displayed | PASS |
| Any Category selection | Return recommendations without category restrictions | Five games returned | PASS |

### Category Validation Findings

- Category selection options are dynamically generated
  from the cleaned dataset.
- Selecting a specific category restricts eligible
  recommendation candidates.
- Selecting Any Category bypasses category restrictions.
- The recommendation system supports fewer results
  when the number of eligible games is limited.
- Empty recommendation results are handled gracefully.
- Backend and dashboard recommendation results were
  consistent for the tested Fantasy and Trivia scenarios.
- The original model evaluation performance was
  preserved following category implementation.

These tests demonstrate successful category filtering
and edge case handling for the tested scenarios.

Category functionality testing was conducted manually
and is separate from the automated Precision@5 model
evaluation and additional validation scenarios.

## 12. Security Configuration

Streamlit security settings are stored in:

`.streamlit/config.toml`

The application is configured with:

- Localhost binding (127.0.0.1)
- Port 8501
- Cross-Origin Resource Sharing protection
- Cross-Site Request Forgery protection
- Usage statistics collection disabled
- Detailed client error messages disabled

The application is intended for local execution.

Additional security controls would be necessary before
public production deployment.

## 13. Monitoring and Maintenance

Run the monitoring script:

```powershell
.\.venv\Scripts\python.exe monitoring.py
```

The monitoring system checks:

- Critical missing dataset values
- Noncritical missing dataset values
- Duplicate game identifiers
- Invalid dataset records
- Dataset size changes
- Feature mean drift
- Model performance

### Monitoring Thresholds

| Monitoring Metric | Threshold |
|---|---:|
| Dataset size change | 10% |
| Feature mean drift | 10% |
| Minimum acceptable Precision@5 | 80% |

Monitoring results are stored in:

`logs/monitoring.log`

The monitoring system reports whether the application
is healthy or requires maintenance.

The tested dataset contains one missing image URL.
This is classified as noncritical because image URLs
are not required by the recommendation algorithm.

Monitoring should be performed periodically and after
dataset or model updates.

## 14. Reproducibility

Application reproducibility was verified using a separate,
fresh Python virtual environment.

Reproducibility testing was repeated following the
implementation of optional board game category filtering.

The temporary environment was created independently
of the original working virtual environment.

All required dependencies were successfully installed
from requirements.txt.

### Reproducibility Verification Results

| Verification Check | Result |
|---|---|
| Fresh virtual environment creation | PASS |
| Dependency installation | PASS |
| Dependency compatibility verification | PASS |
| Automated recommendation tests | PASS |
| Final model evaluation | PASS |
| Streamlit application execution | PASS |
| Fantasy category recommendations | PASS |
| Trivia limited-result handling | PASS |
| No matching games warning | PASS |
| Any Category recommendations | PASS |
| Temporary environment removal | PASS |
| Original environment preservation | PASS |

The final model evaluation reproduced an average
Precision@5 of 100% across the original five evaluation
scenarios, with 25 of 25 recommendations satisfying
the defined relevance criteria.

Category-specific recommendations reproduced the
previously observed board game names and ranking order.

The Streamlit application was successfully executed
on temporary localhost port 8502 while preserving
the original application on port 8501.

The temporary testing environment was removed after
verification, preserving the original working environment.

These results demonstrate successful application
reproducibility within the tested Windows and Python
environment using the documented dependencies.

The results do not guarantee compatibility with every
operating system or Python version.

## 15. Project Structure

```text
Board Game Recommendation System/
|
|-- .streamlit/
|   |-- config.toml
|
|-- charts/
|   |-- bar_chart.png
|   |-- category_chart.png
|   |-- histogram.png
|   |-- scatter_plot.png
|
|-- data/
|   |-- cleaned_boardgames.csv
|   |-- dataset_file.csv
|
|-- logs/
|   |-- monitoring.log
|
|-- app.py
|-- data_exploration.py
|-- evaluation.py
|-- evaluation_baseline.py
|-- evaluation_ranked.py
|-- evaluation_robust.py
|-- monitoring.py
|-- outlier_analysis.py
|-- preprocessing.py
|-- README.md
|-- recommender.py
|-- recommender_baseline.py
|-- recommender_ranked.py
|-- recommender_robust.py
|-- relevance_analysis.py
|-- requirements.txt
|-- test_recommender.py
|-- validation.py
|-- visualizations.py
```

The Python virtual environment (.venv) and generated
Python cache directories (__pycache__) are excluded
from the submission package.

The virtual environment can be recreated using the
installation instructions in Section 7.

## 16. Known Limitations

- Recommendations depend on the available dataset.
- Average user ratings may not represent individual
  customer preferences.
- Average playing times may differ from actual sessions.
- The system does not learn from individual customer
  feedback or purchase history.
- Category filtering depends on the accuracy and
  completeness of the dataset's category labels.
- Customers can select only one preferred game category
  at a time.
- Category filtering may reduce the number of eligible
  board games available for recommendation.
- The system may return fewer recommendations than
  requested when eligible games are limited.
- Category information is used for eligibility filtering
  rather than numerical KNN similarity calculations.
- The evaluation uses predefined relevance criteria
  rather than independently collected customer feedback.
- A high Precision@5 score does not guarantee customer
  satisfaction.
- Category-specific functionality was tested using
  selected scenarios rather than every possible
  category and customer preference combination.
- Dataset updates may require preprocessing and
  reevaluation.
- Feature mean monitoring does not detect every form
  of distribution drift.
- Application reproducibility was verified within the
  tested Windows and Python environment and does not
  guarantee compatibility with all operating systems.
- Additional security controls would be required before
  public production deployment.

## 17. Future Improvements

Potential future enhancements include:

- Support for selecting multiple preferred board game
  categories simultaneously.
- Additional filtering based on board game mechanics.
- Incorporation of category and mechanic information
  into the numerical similarity model.
- Customer feedback collection.
- Personalized recommendation histories.
- Recommendation improvements based on customer
  feedback and purchase history.
- Automated dataset updates and preprocessing.
- Expanded automated category-specific testing.
- Expanded model evaluation and validation scenarios.
- Independent customer satisfaction evaluation.
- Additional statistical distribution drift monitoring.
- Automated monitoring and alert notifications.
- Secure production deployment.
- Cross-platform compatibility testing.

These enhancements could improve recommendation
personalization, system reliability, scalability,
and the overall customer experience.

The current application provides a functional
foundation for future development and expansion.

## 18. Project Information

Project: Board Game Recommendation System

Course: C964 Computer Science Capstone

Institution: Western Governors University

Programming Language: Python

Machine Learning Algorithm: K-Nearest Neighbors

Application Framework: Streamlit
