# Credit Card Approval Prediction

## Full Project Documentation Report

**Project:** Credit Shield AI — Automated Credit Card Approval System  
**Domain:** Finance / FinTech  
**Technology Stack:** Python · Flask · Scikit-Learn · XGBoost · Pandas · NumPy · Matplotlib · HTML · CSS · JavaScript  
**Deployment:** Render.com (Cloud)  
**Date:** July 2026

\---

## Table of Contents

1. [Project Overview](#1-project-overview)
2. [Problem Statement](#2-problem-statement)
3. [Objectives](#3-objectives)
4. [System Architecture](#4-system-architecture)
5. [Dataset Description](#5-dataset-description)
6. [Data Pipeline \& Feature Engineering](#6-data-pipeline--feature-engineering)
7. [Machine Learning Models](#7-machine-learning-models)
8. [Model Evaluation \& Results](#8-model-evaluation--results)
9. [Flask Backend — API Documentation](#9-flask-backend--api-documentation)
10. [Web Application — UI Features](#10-web-application--ui-features)
11. [Project File Structure](#11-project-file-structure)
12. [Deployment Guide](#12-deployment-guide)
13. [Business Use Cases / Scenarios](#13-business-use-cases--scenarios)
14. [Skills Applied](#14-skills-applied)
15. [Limitations \& Future Enhancements](#15-limitations--future-enhancements)
16. [Conclusion](#16-conclusion)

\---

## 1\. Project Overview

**Credit Shield AI** is a full-stack machine learning web application that automates the credit card approval decision process for banks and financial institutions. The system uses historical applicant demographic data and credit repayment records to predict whether a new applicant should be **Approved** or **Rejected** for a credit card.

The application integrates **four classification algorithms**, evaluates their performance using industry-standard metrics, saves the best model, and exposes it through a RESTful Flask API. A premium, interactive web dashboard allows bank analysts, compliance officers, and customers to query the model in real time.

\---

## 2\. Problem Statement

Banks and financial institutions receive thousands of credit card applications every day. A significant portion of these applications are rejected due to factors such as:

* High existing loan balances or past-due payment history
* Insufficient income levels relative to family size
* Short employment duration indicating job instability
* High number of financial dependents
* Low education levels correlating historically with higher default rates

Manually reviewing each application is **time-consuming**, **error-prone**, and **not scalable**. This project solves that problem by automating the screening process using machine learning.

\---

## 3\. Objectives

|#|Objective|
|-|-|
|1|Simulate a realistic applicant and credit history dataset based on the Kaggle Credit Card Approval schema|
|2|Engineer binary classification labels from multi-class delinquency status codes|
|3|Train and compare **four classification algorithms**|
|4|Save and expose the **best-performing model** through a production REST API|
|5|Build a **premium, responsive web dashboard** with four interactive features|
|6|**Deploy** the full application to the cloud (Render.com)|

\---

## 4\. System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        CREDIT SHIELD AI                             │
│                       System Architecture                           │
└─────────────────────────────────────────────────────────────────────┘

  ┌─────────────────────┐         ┌──────────────────────────────┐
  │  data\\\_generator.py  │────────▶│ data/application\\\_record.csv  │
  │                     │         │ data/credit\\\_record.csv        │
  │  Simulates 2,000    │         └──────────────────────────────┘
  │  applicant profiles │                        │
  │  with 48,169 monthly│                        ▼
  │  payment records    │         ┌──────────────────────────────┐
  └─────────────────────┘         │         train.py             │
                                  │                              │
                                  │  ① Load \\\& merge datasets     │
                                  │  ② Feature Engineering       │
                                  │  ③ Train 4 algorithms        │
                                  │  ④ Evaluate performance      │
                                  │  ⑤ Save best model (pkl)     │
                                  │  ⑥ Generate plot images      │
                                  └──────────────────────────────┘
                                               │
                              ┌────────────────┼────────────────┐
                              ▼                ▼                ▼
                    best\\\_model.pkl   roc\\\_comparison.png   feature\\\_importance.png
                              │
                              ▼
                  ┌────────────────────────┐
                  │       app.py           │
                  │  Flask REST API Server │
                  │                        │
                  │  GET  /                │ → Serve Dashboard
                  │  GET  /api/model-info  │ → Return metrics
                  │  POST /api/predict     │ → Single prediction
                  │  POST /api/batch-screen│ → Batch predictions
                  └────────────────────────┘
                              │
                              ▼
            ┌─────────────────────────────────────┐
            │   Premium Web Dashboard (Browser)    │
            │                                     │
            │  Tab 1: Insights Dashboard           │
            │  Tab 2: Analyst Screening            │
            │  Tab 3: Customer Pre-Qualification   │
            │  Tab 4: Compliance Batch Review      │
            └─────────────────────────────────────┘
```

\---

## 5\. Dataset Description

Since external Kaggle credentials are not available in the development environment, a **statistically correlated simulation** of the Kaggle Credit Card Approval dataset schema was built using `data\\\_generator.py`.

### 5.1 Application Record (`application\\\_record.csv`)

Contains **2,000 unique applicant profiles**.

|Column|Description|Example Values|
|-|-|-|
|`ID`|Unique client identifier|5000000–5200000|
|`CODE\\\_GENDER`|Applicant gender|M, F|
|`FLAG\\\_OWN\\\_CAR`|Owns a car|Y, N|
|`FLAG\\\_OWN\\\_REALTY`|Owns real estate|Y, N|
|`CNT\\\_CHILDREN`|Number of children|0–3|
|`AMT\\\_INCOME\\\_TOTAL`|Annual income|30,000–500,000|
|`NAME\\\_INCOME\\\_TYPE`|Source of income|Working, Pensioner, Commercial associate, State servant, Student|
|`NAME\\\_EDUCATION\\\_TYPE`|Education level|Higher education, Secondary / secondary special, Incomplete higher, Lower secondary, Academic degree|
|`NAME\\\_FAMILY\\\_STATUS`|Marital status|Married, Single / not married, Civil marriage, Separated, Widow|
|`NAME\\\_HOUSING\\\_TYPE`|Housing arrangement|House / apartment, Rented apartment, With parents, Municipal apartment, Office apartment, Co-op apartment|
|`DAYS\\\_BIRTH`|Days since birth (negative)|-7,665 to -24,090|
|`DAYS\\\_EMPLOYED`|Days since employment started (negative = employed)|-3650 to 0, or 365243 for Pensioners|
|`FLAG\\\_MOBIL`|Has mobile phone|1 (always)|
|`FLAG\\\_WORK\\\_PHONE`|Has work phone|0, 1|
|`FLAG\\\_PHONE`|Has personal phone|0, 1|
|`FLAG\\\_EMAIL`|Email registered|0, 1|
|`OCCUPATION\\\_TYPE`|Job category|Managers, Accountants, Laborers, Drivers, etc.|
|`CNT\\\_FAM\\\_MEMBERS`|Family members count|1.0–7.0|

### 5.2 Credit Record (`credit\\\_record.csv`)

Contains **48,169 monthly payment records** across all applicants.

|Column|Description|Values|
|-|-|-|
|`ID`|Client identifier (foreign key to application record)|—|
|`MONTHS\\\_BALANCE`|Month offset from most recent (0 = current, -1 = 1 month ago)|0 to -35|
|`STATUS`|Payment status code|`C` (closed), `X` (no loan), `0` (1–29 days), `1` (30–59 days), `2` (60–89 days), `3` (90–119 days), `4` (120–149 days), `5` (150+ days / write-off)|

### 5.3 Risk Correlation Design

The data generator embeds **realistic risk correlations** into the simulated data:

|Risk Factor|Effect on Default Probability|
|-|-|
|Annual Income < 80,000|+3.0 risk score|
|Years Employed < 1 year|+2.0 risk score|
|Children ≥ 3|+1.5 risk score|
|Lower Secondary Education|+1.5 risk score|
|Age < 30|+1.0 risk score|
|Income > 250,000|−2.0 risk score|
|Years Employed > 5 years|−1.5 risk score|
|Higher Education|−1.5 risk score|
|Age > 50|−1.0 risk score|

\---

## 6\. Data Pipeline \& Feature Engineering

### 6.1 Label Creation (Binary Classification)

The multi-class monthly payment STATUS codes are converted into a **binary target variable**:

```
STATUS in \\\['2', '3', '4', '5'] → is\\\_delinquent = 1  (Past due ≥ 60 days OR write-off)
STATUS in \\\['C', 'X', '0', '1'] → is\\\_delinquent = 0  (Performing or minor delays)
```

For each applicant, if they had **at least one delinquent month** in their history:

```
target = 1  → HIGH RISK → REJECTED
target = 0  → LOW RISK  → APPROVED
```

Final class distribution across 2,000 applicants:

```
Class 0 (Approved): 68.05%
Class 1 (Rejected): 31.95%
```

### 6.2 Feature Preprocessing

|Step|Transformation|
|-|-|
|Missing `OCCUPATION\\\_TYPE`|Filled with `'Unknown'`|
|`DAYS\\\_BIRTH`|Converted to `AGE` in years (`abs(DAYS\\\_BIRTH) / 365.25`)|
|`DAYS\\\_EMPLOYED`|Converted to `YEARS\\\_EMPLOYED` (Pensioners assigned 0)|
|`CODE\\\_GENDER`|Encoded: M=1, F=0|
|`FLAG\\\_OWN\\\_CAR`|Encoded: Y=1, N=0|
|`FLAG\\\_OWN\\\_REALTY`|Encoded: Y=1, N=0|
|`FLAG\\\_MOBIL`|Dropped (always 1, zero variance)|
|`ID`|Dropped (identifier, not a feature)|
|Categorical columns|One-Hot Encoded (5 columns → 36 dummy columns)|
|Numerical columns|`StandardScaler` (zero mean, unit variance)|

### 6.3 Train / Test Split

```
Total samples: 2,000
Train set: 1,600 (80%)
Test set: 400 (20%)
Stratified split to preserve class proportions
```

### 6.4 Final Feature Vector

After preprocessing, each applicant is represented by **47 features** including:

* `CODE\\\_GENDER`, `FLAG\\\_OWN\\\_CAR`, `FLAG\\\_OWN\\\_REALTY`
* `CNT\\\_CHILDREN`, `AMT\\\_INCOME\\\_TOTAL`, `AGE`, `YEARS\\\_EMPLOYED`, `CNT\\\_FAM\\\_MEMBERS`
* `FLAG\\\_WORK\\\_PHONE`, `FLAG\\\_PHONE`, `FLAG\\\_EMAIL`
* 36 one-hot encoded categorical columns

\---

## 7\. Machine Learning Models

Four classification algorithms were trained and evaluated:

### 7.1 Logistic Regression

|Parameter|Value|
|-|-|
|Solver|LBFGS (default)|
|Class weight|Balanced|
|Max iterations|1,000|
|Random state|42|

**Description:** A linear model that estimates the probability of default by computing a weighted sum of features through a logistic sigmoid function. Used as a baseline due to interpretability.

\---

### 7.2 Decision Tree Classifier

|Parameter|Value|
|-|-|
|Max depth|5|
|Class weight|Balanced|
|Random state|42|

**Description:** A tree-based model that partitions applicant feature space using recursive binary splits. Highly interpretable but prone to overfitting without depth constraints.

\---

### 7.3 Random Forest Classifier ✅ **Best Model**

|Parameter|Value|
|-|-|
|Number of estimators|100|
|Max depth|8|
|Class weight|Balanced|
|Random state|42|

**Description:** An ensemble of 100 independently trained decision trees that aggregates predictions by majority vote. Robust to overfitting, handles feature interactions well, and outputs calibrated probability estimates. **Selected as the production model** due to the highest ROC AUC score.

\---

### 7.4 XGBoost Gradient Boosting Classifier

|Parameter|Value|
|-|-|
|Number of estimators|100|
|Max depth|5|
|Learning rate|0.1|
|Scale positive weight|Computed from class ratio|
|Evaluation metric|logloss|
|Random state|42|

**Description:** An advanced gradient boosting algorithm that iteratively builds shallow trees to correct residual errors from previous iterations. Known for high accuracy in structured/tabular datasets and banking competition benchmarks.

\---

## 8\. Model Evaluation \& Results

### 8.1 Performance Comparison Table

|Model|Accuracy|Precision|Recall|F1-Score|ROC AUC|
|-|-|-|-|-|-|
|**Random Forest** ✅|**81.75%**|**66.47%**|**86.72%**|**0.7525**|**0.8751**|
|XGBoost|81.50%|68.24%|78.91%|0.7319|0.8636|
|Decision Tree|81.75%|65.71%|89.84%|0.7591|0.8595|
|Logistic Regression|77.50%|61.73%|78.13%|0.6897|0.8473|

### 8.2 Metric Definitions

|Metric|Definition|Why It Matters Here|
|-|-|-|
|**Accuracy**|(TP+TN) / Total|Overall correctness|
|**Precision**|TP / (TP+FP)|Of all predicted rejects, how many truly are risky?|
|**Recall**|TP / (TP+FN)|Of all actual risky applicants, how many did we catch?|
|**F1-Score**|Harmonic mean of Precision \& Recall|Balanced measure when classes are imbalanced|
|**ROC AUC**|Area under ROC curve|**Primary selection metric** — measures discrimination ability across all probability thresholds|

> \\\[!NOTE]
> \\\*\\\*Recall is especially important\\\*\\\* in credit risk. A false negative (approving a bad applicant) is far more costly to banks than a false positive (rejecting a good applicant). Random Forest achieves the best balance with 86.72% recall.

### 8.3 Top 15 Feature Importances (Random Forest)

Based on Gini impurity reduction averaged across 100 trees:

|Rank|Feature|Importance|
|-|-|-|
|1|`YEARS\\\_EMPLOYED`|Highest — Employment duration is the #1 predictor|
|2|`AMT\\\_INCOME\\\_TOTAL`|Annual income directly correlates with repayment ability|
|3|`AGE`|Older applicants have more stable financial histories|
|4|`CNT\\\_FAM\\\_MEMBERS`|Higher family dependents increase financial pressure|
|5|`CNT\\\_CHILDREN`|Similar to family size|
|6|`NAME\\\_EDUCATION\\\_TYPE\\\_Higher education`|Higher education reduces default risk|
|7|`NAME\\\_INCOME\\\_TYPE\\\_Working`|Working vs Pensioner vs Commercial|
|8|`NAME\\\_FAMILY\\\_STATUS\\\_Married`|Married applicants show statistically lower risk|
|9|`FLAG\\\_OWN\\\_REALTY`|Property ownership signals financial stability|
|10|`FLAG\\\_OWN\\\_CAR`|Asset ownership indicator|

### 8.4 Live API Verification Results

```
Applicant Profile Name                        | Score | Risk Level  | Approved? | Prob  
==========================================================================================
Profile 1: High Income, Long Tenure (Safe)    | 810   | Low Risk    | Approved  | 92.9% 
Profile 2: Low Income, Short Tenure (Risky)   | 447   | High Risk   | Rejected  | 26.9% 
Profile 3: Pensioner, Stable Profile          | 434   | High Risk   | Rejected  | 24.4% 
Profile 4: Young Working, Mid Income          | 545   | High Risk   | Rejected  | 44.6% 
```

\---

## 9\. Flask Backend — API Documentation

**Base URL (local):** `http://localhost:5000`  
**Base URL (cloud):** `https://credit-shield-ai.onrender.com`

\---

### 9.1 GET `/`

**Description:** Renders the main web dashboard HTML page.  
**Response:** HTML page (200 OK)

\---

### 9.2 GET `/api/model-info`

**Description:** Returns the active model name, all four model metrics, and the feature column list.

**Response (200 OK):**

```json
{
  "status": "success",
  "active\\\_model": "Random Forest",
  "all\\\_metrics": {
    "Random Forest":         { "Accuracy": 0.8175, "Precision": 0.6647, "Recall": 0.8672, "F1-Score": 0.7525, "ROC AUC": 0.8751 },
    "XGBoost":               { "Accuracy": 0.8150, "Precision": 0.6824, "Recall": 0.7891, "F1-Score": 0.7319, "ROC AUC": 0.8636 },
    "Decision Tree":         { "Accuracy": 0.8175, "Precision": 0.6571, "Recall": 0.8984, "F1-Score": 0.7591, "ROC AUC": 0.8595 },
    "Logistic Regression":   { "Accuracy": 0.7750, "Precision": 0.6173, "Recall": 0.7813, "F1-Score": 0.6897, "ROC AUC": 0.8473 }
  },
  "features": \\\["CODE\\\_GENDER", "FLAG\\\_OWN\\\_CAR", "...", "OCCUPATION\\\_TYPE\\\_Unknown"]
}
```

\---

### 9.3 POST `/api/predict`

**Description:** Accepts a single applicant's profile and returns a prediction with credit score, risk level, and probabilities.

**Request Body (JSON):**

```json
{
  "gender":        "F",
  "age":           42,
  "income":        220000,
  "years\\\_employed": 8.0,
  "education":     "Higher education",
  "family\\\_status": "Married",
  "children":      0,
  "fam\\\_members":   2,
  "own\\\_car":       "Y",
  "own\\\_realty":    "Y",
  "housing":       "House / apartment",
  "income\\\_type":   "Commercial associate",
  "occupation":    "Managers",
  "work\\\_phone":    0,
  "phone":         1,
  "email":         1
}
```

**Response (200 OK):**

```json
{
  "status":               "success",
  "prediction":           "Approved",
  "credit\\\_score":         810,
  "risk\\\_level":           "Low Risk",
  "approval\\\_probability": 0.929,
  "rejection\\\_probability": 0.071,
  "model":                "Random Forest"
}
```

**Credit Score Formula:**

```
credit\\\_score = int(300 + (approval\\\_probability × 550))
Range: 300 (worst) → 850 (best) — mirrors FICO scoring range
```

**Risk Level Thresholds:**

|Risk Level|Rejection Probability|
|-|-|
|Low Risk|< 20%|
|Medium Risk|20% – 50%|
|High Risk|> 50%|

\---

### 9.4 POST `/api/batch-screen`

**Description:** Processes a list of applicants simultaneously. Used by compliance officers to batch-screen portfolios.

**Request Body (JSON):**

```json
{
  "applicants": \\\[
    { "name": "Jane Doe", "income": 150000, "years\\\_employed": 6, ... },
    { "name": "John Smith", "income": 30000, "years\\\_employed": 0.5, ... }
  ]
}
```

**Response (200 OK):**

```json
{
  "status": "success",
  "model": "Random Forest",
  "results": \\\[
    { "name": "Jane Doe", "prediction": "Approved", "score": 760, "approval\\\_prob": 0.838, "age": 35.0, "income": 150000.0 },
    { "name": "John Smith", "prediction": "Rejected", "score": 410, "approval\\\_prob": 0.202, "age": 22.0, "income": 30000.0 }
  ]
}
```

\---

## 10\. Web Application — UI Features

The frontend is a single-page, dark-mode glassmorphic dashboard built with vanilla **HTML, CSS, and JavaScript** using the **Inter** and **Outfit** Google Fonts, **Font Awesome** icons, and **Chart.js** for interactive charts.

### Tab 1: Insights Dashboard

* **4 KPI Cards:** Best classifier name, top accuracy %, max ROC AUC, default label rule
* **Interactive Bar Chart:** Side-by-side comparison of all 4 models across 5 metrics (using Chart.js)
* **ROC Curve Image:** Pre-rendered comparison plot from training
* **Feature Importance Image:** Top 15 features and their relative impact
* **Risk Factor Explanation:** Plain-English description of key risk determinants

### Tab 2: Analyst Screening Portal

* Complete **18-field applicant form** grouped into sections: Demographics, Assets, Employment \& Finance
* **Auto-fill Safe Profile** button: Pre-populates a high-income, long-tenured, married, educated profile
* **Auto-fill Risky Profile** button: Pre-populates a low-income, young, heavily indebted profile
* **Outcome Panel:** Credit Score gauge bar, approval/rejection probability breakdown, risk tier badge, active model name
* **Dynamic Reason List:** Auto-generates explanation text (e.g., "Stable employment: 8 years tenure (+)")

### Tab 3: Customer Eligibility Self-Check

* Simplified 6-field form for customers (income, employment, education, age, car, realty)
* Does **not** run a hard inquiry
* Displays eligibility score, progress bar visualization, and custom improvement tips

### Tab 4: Compliance Batch Review

* One-click **"Run Simulated Batch Screening"** button launches 5 compliance scenarios
* Results displayed in a sortable table with prediction badges, credit scores, income, and delinquency flags
* Red warning flags auto-applied to rejected applicants (`HIGH DELINQUENCY RISK`)

\---

## 11\. Project File Structure

```
c:\\\\credit card\\\\
│
├── app.py                  # Flask REST API server
├── train.py                # ML pipeline: preprocess, train, evaluate, save
├── data\\\_generator.py       # Simulated dataset generator
├── requirements.txt        # Python dependencies
├── Procfile                # Render/Heroku process definition
├── render.yaml             # Render.com cloud deployment config
├── .gitignore              # Git exclusion rules
│
├── data/
│   ├── application\\\_record.csv   # 2,000 applicant profiles
│   └── credit\\\_record.csv        # 48,169 monthly payment records
│
├── best\\\_model.pkl          # Serialized Random Forest model + scaler + metadata
│
├── static/
│   ├── css/
│   │   └── styles.css      # Premium glassmorphic stylesheet
│   ├── js/
│   │   └── main.js         # Frontend logic, API calls, Chart.js rendering
│   └── images/
│       ├── roc\\\_comparison.png        # ROC curve comparison plot
│       └── feature\\\_importance.png   # Feature importance bar chart
│
└── templates/
    └── index.html          # Jinja2 HTML template (dashboard)
```

\---

## 12\. Deployment Guide

### Local Development

```powershell
# 1. Create and activate virtual environment
python -m venv venv
.\\\\venv\\\\Scripts\\\\Activate.ps1

# 2. Install dependencies
pip install -r requirements.txt

# 3. Train the model (generates data, trains 4 models, saves best\\\_model.pkl)
python train.py

# 4. Start Flask development server
python app.py
# App available at: http://localhost:5000
```

### Cloud Deployment — Render.com

|Step|Action|
|-|-|
|1|Push code to GitHub repository|
|2|Sign in to [render.com](https://render.com) with GitHub|
|3|Create new **Web Service** → select your GitHub repo|
|4|Build Command: `pip install -r requirements.txt \\\&\\\& python train.py`|
|5|Start Command: `gunicorn app:app --bind 0.0.0.0:$PORT --workers 1 --timeout 120`|
|6|Instance Type: **Free**|
|7|Click **Deploy**|

Live URL format: `https://credit-shield-ai.onrender.com`

> \\\[!NOTE]
> Render free tier builds take \\\~3–5 minutes as `python train.py` trains all 4 models from scratch. The model is retrained fresh on every deployment.

\---

## 13\. Business Use Cases / Scenarios

### Scenario 1 — Automated Credit Card Application Screening

A **bank credit analyst** enters an applicant's financial profile into the Analyst Screening tab. The model returns an instant Approved/Rejected prediction with credit score and probability breakdown, enabling the analyst to prioritize applications needing manual review.

### Scenario 2 — High-Risk Applicant Identification (Compliance Review)

A **financial compliance officer** uses the Compliance Batch Review tab to screen five applicants simultaneously. The pipeline automatically converts multi-class payment status codes into binary labels and flags applicants with 60+ day delinquency histories as `HIGH DELINQUENCY RISK`.

### Scenario 3 — Customer Self-Service Eligibility Check

A **prospective customer** uses the Eligibility Self-Check tab to enter their basic financial details before submitting a formal application. The system predicts their likelihood of approval and provides custom improvement tips (e.g., "Stay at your current job for 2+ years to improve score").

\---

## 14\. Skills Applied

|Skill|Application|
|-|-|
|**Python**|All backend logic, data simulation, preprocessing, training|
|**NumPy**|Array operations, probability sampling, vectorized math|
|**Pandas**|Data loading, merging, feature engineering, one-hot encoding|
|**Scikit-Learn**|Train-test split, StandardScaler, Logistic Regression, Decision Tree, Random Forest, all metrics|
|**XGBoost**|Gradient boosted tree classifier with class weight balancing|
|**Matplotlib**|ROC curve and Feature Importance plot generation|
|**Flask**|REST API server, Jinja2 template rendering|
|**Gunicorn**|Production WSGI server for cloud deployment|
|**HTML / CSS / JavaScript**|Premium glassmorphic UI dashboard|
|**Chart.js**|Interactive multi-model metrics comparison chart|
|**Git / GitHub**|Version control and source code hosting|
|**Render.com**|Cloud deployment with auto-build pipeline|
|**Decision Tree Learning**|Trained, tuned, evaluated DT classifier|
|**Machine Learning Algorithms**|4 classifiers implemented and compared|
|**Artificial Intelligence**|ML-powered real-time credit decision engine|

\---

## 15\. Limitations \& Future Enhancements

### Current Limitations

|Limitation|Details|
|-|-|
|Simulated Dataset|Not using real applicant data due to privacy constraints|
|No Database|Applications are not persisted; each prediction is stateless|
|Single Model|Only one model (best) is served at any time|
|No Authentication|The API and dashboard are open without user login|
|Free Tier Latency|Render free tier cold starts take 30–60 seconds|

### Suggested Future Enhancements

|Enhancement|Priority|
|-|-|
|**Connect to real Kaggle credit dataset** using authenticated API|High|
|**Add PostgreSQL database** to store applicant history and decision audit trail|High|
|**Multi-model A/B testing** — let analysts choose which model to query|Medium|
|**IBM Watson Machine Learning** deployment pipeline for enterprise-scale serving|Medium|
|**SHAP explainability** — model-agnostic feature attribution per prediction|Medium|
|**JWT Authentication** — secure analyst and customer portals separately|Medium|
|**PDF Report Generation** — export applicant assessment as downloadable PDF|Low|
|**Bulk CSV Upload** for compliance batch review instead of hardcoded scenarios|Low|
|**Hyperparameter tuning** with GridSearchCV or Optuna for higher accuracy|Low|

\---

## 16\. Conclusion

**Credit Shield AI** successfully demonstrates an end-to-end machine learning application for automated credit card approval prediction in the financial sector.

Key accomplishments:

* **2,000 synthetic applicant records** with realistic correlation between risk factors and delinquency history were generated
* **4 classification algorithms** were trained, evaluated, and compared — **Random Forest achieved the best ROC AUC of 0.8751**
* A **production-ready Flask REST API** serves real-time single and batch predictions
* A **premium glassmorphic web dashboard** delivers all four use case scenarios with dynamic charts and interactive forms
* The application is **deployed to Render.com** with automated build and training pipeline

This project demonstrates practical application of machine learning in finance, covering the complete data science lifecycle: **data generation → preprocessing → modeling → evaluation → API serving → deployment**.

\---

*Documentation prepared for Credit Shield AI — Credit Card Approval Prediction Project*  
*Built using Python 3.14, Flask 3.1, Scikit-Learn 1.9, XGBoost 3.3*



