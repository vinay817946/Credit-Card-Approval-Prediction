# Component Design

## User Interface

- HTML
- CSS
- Bootstrap

Responsibilities:
- Collect applicant information
- Display prediction

---

## Flask Backend

Responsibilities

- Handle requests
- Validate inputs
- Load ML model
- Return prediction

---

## Machine Learning Component

Contains

- Logistic Regression
- Decision Tree
- Random Forest
- XGBoost

Responsibilities

- Train
- Evaluate
- Predict

---

## IBM Watson ML Component

Responsibilities

- Deploy model
- Provide REST endpoint
- Handle cloud predictions

---

## Overall Component Interaction

User

↓

Frontend

↓

Flask Backend

↓

Preprocessing

↓

ML Model

↓

Prediction

↓

Frontend