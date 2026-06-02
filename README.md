# SpaceX Falcon 9 Landing Prediction

## IBM Data Science Professional Certificate Capstone Project

This project was completed as part of the IBM Data Science Professional Certificate Capstone.

The objective of this project is to analyze historical SpaceX Falcon 9 launch data and build machine learning models capable of predicting whether the first stage of a Falcon 9 rocket will successfully land.

---

## Project Overview

SpaceX significantly reduces launch costs through the recovery and reuse of Falcon 9 first-stage boosters.

This project investigates:

- Launch success trends
- Launch site performance
- Payload characteristics
- Orbit analysis
- Landing outcomes
- Predictive modeling of booster landing success

---

## Project Workflow

### 1. Data Collection

- SpaceX REST API
- Wikipedia Web Scraping using BeautifulSoup

### 2. Data Wrangling

- Missing value treatment
- Feature engineering
- Data cleaning
- Target variable creation

### 3. Exploratory Data Analysis

- Data visualization using Matplotlib and Seaborn
- SQL analysis using SQLite

### 4. Interactive Visual Analytics

- Folium maps
- Plotly Dash dashboard

### 5. Predictive Analysis

Machine learning models:

- Logistic Regression
- Support Vector Machine (SVM)
- Decision Tree Classifier
- K-Nearest Neighbors (KNN)

Hyperparameter tuning was performed using GridSearchCV.

---

## Repository Structure

```text
IBM-Data-Science-Capstone/
├── dashboard/
├── datasets/
├── notebooks/
├── presentation/
├── screenshots/
└── README.md
```

---

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Dash
- Folium
- BeautifulSoup
- SQLite
- Scikit-Learn

---

## Results

- Launch success rates improved significantly over time.
- Launch site and orbit type influence mission outcomes.
- Interactive dashboards and maps provided operational insights.
- Machine learning models achieved approximately 83% prediction accuracy.

---

## Author

Harasis Singh Batra