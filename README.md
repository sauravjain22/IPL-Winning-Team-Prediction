# 🏏 IPL Winning Team Prediction

A machine learning project that predicts the probability of the chasing team winning an IPL match based on the current match situation.

The project uses historical IPL ball-by-ball data, performs feature engineering, compares multiple machine learning models, and provides live predictions through a Streamlit web application.

---

## Project Overview

During the second innings of a T20 match, the probability of winning changes after every ball. This project estimates that probability using historical IPL data and the current match state.

The application accepts live match information such as score, target, wickets remaining, and balls left, then predicts the batting team's chances of winning.

---

## Features

- Predicts the batting team's winning probability
- Interactive Streamlit web application
- Feature engineering using live match information
- Multiple machine learning models evaluated
- Complete end-to-end machine learning workflow
- Clean and reusable prediction pipeline

---

## Dataset

The project uses the IPL Ball-by-Ball Dataset containing:

- Match information
- Ball-by-ball delivery data
- Match results
- Team details
- Venue information

Dataset Files:

- `matches.csv`
- `deliveries.csv`

---

## Project Workflow

```

Raw Data
↓
Data Cleaning
↓
Feature Engineering
↓
Data Leakage Detection
↓
Model Training
↓
Model Evaluation
↓
Pipeline Creation
↓
Streamlit Deployment

```

---

## Feature Engineering

The following features were created during preprocessing:

| Feature | Description |
|---------|-------------|
| Target | Runs required to win |
| Current Score | Runs scored by batting team |
| Runs Left | Remaining runs to chase |
| Balls Left | Remaining deliveries |
| Wickets Remaining | Wickets still available |
| Current Run Rate | Current scoring rate |
| Required Run Rate | Required scoring rate |

---

## Data Cleaning

The preprocessing pipeline included:

- Removed unnecessary columns
- Removed Duckworth-Lewis affected matches
- Removed matches without results
- Handled missing values
- Filtered invalid records
- Created match-level features

---

## Data Leakage

During development, an unexpectedly high model accuracy was observed.

After investigation, the issue was identified as **data leakage** caused by randomly splitting ball-by-ball rows from the same match into both training and testing datasets.

To solve this problem:

- Match IDs were used as grouping variables.
- Training and testing data were split at the match level using `GroupShuffleSplit`.
- This ensured that deliveries from the same match never appeared in both datasets.

This produced a much more realistic evaluation of model performance.

---

## Machine Learning Models

The following algorithms were trained and compared:

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

The final deployed model is:

**Logistic Regression**

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Joblib
- Streamlit

---

## Project Structure

```

IPL-Winning-Team-Prediction/

├── Data/
│ ├── deliveries.csv
│ └── matches.csv
│
├── Models/
│ └── final_pipeline.pkl
│
├── notebooks/
│ ├── 01_Data_Understanding.ipynb
│ └── 02_Model_Testing.ipynb
│
├── images/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md

```

---

## Installation

Clone the repository

```bash
git clone https://github.com/your-username/IPL-Winning-Team-Prediction.git
```

Move into the project directory

```bash
cd IPL-Winning-Team-Prediction
```

Install the required packages

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Application

The Streamlit application allows users to enter:

- Batting Team
- Bowling Team
- City
- Target
- Current Score
- Runs Left
- Balls Left
- Wickets Remaining

The application automatically calculates:

- Current Run Rate
- Required Run Rate

Finally, it predicts the batting team's probability of winning.

---

## Future Improvements

Possible future enhancements include:

- Support for newer IPL seasons
- Team logos and enhanced UI
- Win probability visualization
- SHAP-based model explainability
- Live score integration using a cricket API

---

## Author

**Saurabh Jain**

M.Sc. Information Technology

Machine Learning & Data Science Enthusiast