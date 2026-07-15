# \# 🛡️ Credit Shield AI: Automated Credit Card Approval System

# 

# \[!\[Live Demo](https://img.shields.io/badge/Live\_Demo-credit--shield--ai.onrender.com-blue?style=for-the-badge)](https://credit-shield-ai.onrender.com/)

# \[!\[Python](https://img.shields.io/badge/Python-3.14-green?style=for-the-badge\&logo=python)](#)

# \[!\[Flask](https://img.shields.io/badge/Flask-3.1-black?style=for-the-badge\&logo=flask)](#)

# \[!\[Scikit-Learn](https://img.shields.io/badge/scikit--learn-1.9-orange?style=for-the-badge\&logo=scikit-learn)](#)

# 

# Credit Shield AI is a full-stack machine learning web application that automates the credit card approval decision process for banks and financial institutions. By analyzing historical applicant demographic data and credit repayment records, the system predicts whether a new applicant should be \*\*Approved\*\* or \*\*Rejected\*\*.

# 

# The application trains and evaluates four classification algorithms, automatically selecting the best performer to serve predictions via a Flask REST API and an interactive, premium glassmorphic web dashboard.

# 

# \## 🚀 Live Demo

# \*\*Access the live web application here:\*\* \[https://credit-shield-ai.onrender.com/](https://credit-shield-ai.onrender.com/)

# 

# \*(Note: Hosted on Render's free tier, so the first request after 15 minutes of inactivity may take 30-60 seconds to wake up).\*

# 

# \---

# 

# \## ✨ Features

# 

# \- \*\*End-to-End ML Pipeline\*\*: Generates simulated demographic/credit data, engineers features, trains models, evaluates metrics, and saves the best model.

# \- \*\*Four Classification Models\*\*: Logistic Regression, Decision Tree, Random Forest (Best model: ROC AUC \~0.875), and XGBoost.

# \- \*\*RESTful API\*\*: Endpoints for single predictions, batch screening, and model metadata.

# \- \*\*Premium Glassmorphic Dashboard\*\*:

# &#x20; - \*\*Insights Dashboard\*\*: View model comparisons, ROC curves, and feature importance.

# &#x20; - \*\*Analyst Screening Portal\*\*: Comprehensive form for detailed applicant evaluation.

# &#x20; - \*\*Customer Eligibility Self-Check\*\*: Quick pre-qualification check for prospective applicants.

# &#x20; - \*\*Compliance Batch Review\*\*: Run simulated batch screenings to identify high-risk profiles instantly.

# 

# \---

# 

# \## 🛠️ Technology Stack

# 

# \*\*Backend / Machine Learning:\*\*

# \- Python 3

# \- Scikit-Learn

# \- XGBoost

# \- Pandas \& NumPy

# \- Matplotlib (for visualization generation)

# \- Flask (REST API Server)

# \- Gunicorn (Production WSGI)

# 

# \*\*Frontend:\*\*

# \- HTML5 \& CSS3 (Glassmorphic Design)

# \- Vanilla JavaScript

# \- Chart.js (Interactive data visualization)

# 

# \*\*Deployment:\*\*

# \- Render.com

# 

# \---

# 

# \## 📂 Project Structure

# 

# ```

# c:\\credit card\\

# │

# ├── app.py                  # Flask REST API server

# ├── train.py                # ML pipeline: preprocess, train, evaluate, save

# ├── data\_generator.py       # Simulated dataset generator

# ├── requirements.txt        # Python dependencies

# ├── Procfile                # Render/Heroku process definition

# ├── render.yaml             # Render.com cloud deployment config

# ├── README.md               # Project documentation

# │

# ├── data/

# │   ├── application\_record.csv   # Applicant profiles (generated)

# │   └── credit\_record.csv        # Monthly payment records (generated)

# │

# ├── best\_model.pkl          # Serialized active model + scaler + metadata

# │

# ├── static/

# │   ├── css/styles.css      # Premium stylesheet

# │   ├── js/main.js          # Frontend logic \& Chart.js rendering

# │   └── images/             # Generated plots (ROC, feature importance)

# │

# └── templates/

# &#x20;   └── index.html          # Main HTML dashboard template

# ```

# 

# \---

# 

# \## 💻 Running Locally

# 

# \### 1. Clone the repository

# ```bash

# git clone https://github.com/YOUR\_USERNAME/credit-shield-ai.git

# cd credit-shield-ai

# ```

# 

# \### 2. Set up a Virtual Environment

# ```bash

# python -m venv venv

# \# Windows:

# .\\venv\\Scripts\\activate

# \# Mac/Linux:

# source venv/bin/activate

# ```

# 

# \### 3. Install Dependencies

# ```bash

# pip install -r requirements.txt

# ```

# 

# \### 4. Train the Model (Required for first run)

# This script generates the synthetic dataset, trains all four ML models, evaluates them, and saves `best\_model.pkl`.

# ```bash

# python train.py

# ```

# 

# \### 5. Start the Flask Server

# ```bash

# python app.py

# ```

# The application will be available at `http://localhost:5000`

# 

# \---

# 

# \## 🔌 API Endpoints

# 

# \### `GET /`

# Renders the main web dashboard.

# 

# \### `GET /api/model-info`

# Returns active model metrics, comparisons, and expected feature columns.

# 

# \### `POST /api/predict`

# Accepts a single applicant's JSON profile and returns a prediction, credit score, risk level, and probabilities.

# ```json

# // Request Example

# {

# &#x20; "income": 220000, "years\_employed": 8.0, "age": 42,

# &#x20; "education": "Higher education", "own\_realty": "Y", ...

# }

# 

# // Response Example

# {

# &#x20; "status": "success",

# &#x20; "prediction": "Approved",

# &#x20; "credit\_score": 810,

# &#x20; "approval\_probability": 0.929,

# &#x20; "risk\_level": "Low Risk",

# &#x20; "model": "Random Forest"

# }

# ```

# 

# \### `POST /api/batch-screen`

# Accepts a list of applicants and returns predictions for all of them simultaneously.

# 

# \---

# 

# \## 📊 Machine Learning Evaluation

# 

# The system automatically handles class imbalance (default rate \~32%) and evaluates models primarily on \*\*ROC AUC\*\* and \*\*Recall\*\*. Missing a bad applicant (False Negative) is costlier than rejecting a good one (False Positive).

# 

# | Model | Accuracy | Precision | Recall | F1-Score | ROC AUC |

# |-------|----------|-----------|--------|----------|---------|

# | \*\*Random Forest\*\* | \~81.8% | \~66.5% | \~86.7% | \~0.75 | \*\*\~0.875\*\* |

# | XGBoost | \~81.5% | \~68.2% | \~78.9% | \~0.73 | \~0.864 |

# | Decision Tree | \~81.8% | \~65.7% | \~89.8% | \~0.76 | \~0.860 |

# | Logistic Regression | \~77.5% | \~61.7% | \~78.1% | \~0.69 | \~0.847 |

# 

# \*Note: Metrics may vary slightly upon retraining due to random data generation.\*

# 

# \---

# 

# \## 📄 License

# This project is created for educational and demonstration purposes.



