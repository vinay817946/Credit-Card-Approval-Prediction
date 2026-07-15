# \# 🎬 Credit Shield AI — Project Demonstration Guide

# 

# \*\*Purpose:\*\* Step-by-step walkthrough for presenting the Credit Card Approval Prediction system to evaluators, professors, interviewers, or stakeholders.

# 

# \---

# 

# \## 📋 Pre-Demo Checklist

# 

# Before starting the demonstration, verify the following:

# 

# \- \[ ] Python 3.x installed → `python --version`

# \- \[ ] Virtual environment created in `c:\\\\credit card\\\\venv\\\\`

# \- \[ ] All packages installed → `.\\\\venv\\\\Scripts\\\\pip list`

# \- \[ ] `best\\\_model.pkl` exists in project root

# \- \[ ] Flask server is NOT already running on port 5000

# 

# \---

# 

# \## 🚀 Step 1 — Start the Application

# 

# Open a \*\*PowerShell terminal\*\* in `c:\\\\credit card\\\\` and run:

# 

# ```powershell

# \# Activate virtual environment

# .\\venv\\Scripts\\Activate.ps1

# 

# \# Start the Flask web server

# python app.py

# ```

# 

# \*\*Expected console output:\*\*

# ```

# &#x20;\* Serving Flask app 'app'

# &#x20;\* Debug mode: off

# &#x20;\* Running on all addresses (0.0.0.0)

# &#x20;\* Running on http://127.0.0.1:5000

# Press CTRL+C to quit

# ```

# 

# Now open your browser and go to:

# ```

# http://localhost:5000

# ```

# 

# > ✅ \*\*You should see the dark-mode Credit Shield AI dashboard load instantly.\*\*

# 

# \---

# 

# \## 🖥️ Step 2 — Demo: Insights Dashboard Tab

# 

# \*\*This is the first tab visible when you open the app.\*\*

# 

# \### What to Point Out:

# 

# 1\. \*\*Sidebar Navigation\*\* — Highlight the 4 tabs:

# &#x20;  - Insights Dashboard

# &#x20;  - Analyst Screening

# &#x20;  - Customer Eligibility

# &#x20;  - Compliance Batch Review

# 

# 2\. \*\*Active Model Badge\*\* (bottom-left of sidebar):

# &#x20;  - Should display: `Random Forest`

# &#x20;  - Green dot indicates model is live and loaded

# 

# 3\. \*\*KPI Summary Cards\*\* (top row, 4 cards):

# 

# &#x20;  | Card | Value to Show |

# &#x20;  |------|--------------|

# &#x20;  | Best Classifier | `XGBoost / Random Forest` |

# &#x20;  | Top Accuracy | `81.8%` |

# &#x20;  | Max ROC AUC | `0.875` |

# &#x20;  | Default Label Rule | `60+ Days` |

# 

# 4\. \*\*Model Evaluation Comparison Chart:\*\*

# &#x20;  - Interactive grouped bar chart showing 5 metrics for all 4 models

# &#x20;  - Hover over bars to see exact values

# &#x20;  - Point out Random Forest has highest AUC bar

# 

# 5\. \*\*ROC Curve Comparison Image:\*\*

# &#x20;  - 4 colored curves — higher and to the left is better

# &#x20;  - Random Forest (orange/green) is topmost

# 

# 6\. \*\*Feature Importance Chart:\*\*

# &#x20;  - Top 15 bars showing `YEARS\\\_EMPLOYED` and `AMT\\\_INCOME\\\_TOTAL` as most influential

# 

# \### 🗣️ Talking Points:

# > \*"The Insights Dashboard gives a complete overview of how all four ML models performed. Our system automatically selected Random Forest as the production model because it achieved the highest ROC AUC of 0.875. The feature importance shows that employment duration and income are the strongest predictors of credit default — which makes real-world sense."\*

# 

# \---

# 

# \## 🕵️ Step 3 — Demo: Analyst Screening Portal

# 

# \*\*Click "Analyst Screening" in the left sidebar.\*\*

# 

# \### Demo A: Safe Applicant (Expected: APPROVED)

# 

# 1\. Click the \*\*"Auto-fill Safe Profile"\*\* button (blue secondary button)

# 2\. The form auto-populates with:

# 

# &#x20;  | Field | Value |

# &#x20;  |-------|-------|

# &#x20;  | Gender | Female |

# &#x20;  | Age | 42 |

# &#x20;  | Family Status | Married |

# &#x20;  | Children | 0 |

# &#x20;  | Family Size | 2 |

# &#x20;  | Education | Higher Education |

# &#x20;  | Owns Car | Yes |

# &#x20;  | Owns Real Estate | Yes |

# &#x20;  | Housing | House / Apartment |

# &#x20;  | Annual Income | $220,000 |

# &#x20;  | Income Type | Commercial Associate |

# &#x20;  | Years Employed | 8 |

# &#x20;  | Occupation | Managers |

# &#x20;  | Email | Checked |

# &#x20;  | Phone | Checked |

# 

# 3\. Click \*\*"Evaluate Applicant"\*\* button

# 

# \### ✅ Expected Result (Safe Profile):

# 

# ```

# ┌─────────────────────────────────────┐

# │          ✅ APPROVED                 │

# │                                     │

# │  AI Risk Rating Score: 810          │

# │  ████████████████████░░░  (High)    │

# │                                     │

# │  Approval Probability:  92.9%       │

# │  Rejection Probability:  7.1%       │

# │  Risk Tier:         Low Risk        │

# │  Model Used:        Random Forest   │

# │                                     │

# │  Key Factors:                       │

# │  • Stable employment: 8 years (+)   │

# │  • Strong income: $220,000 (+)      │

# │  • Higher education profile (+)     │

# │  • Real estate ownership (+)        │

# └─────────────────────────────────────┘

# ```

# 

# \---

# 

# \### Demo B: Risky Applicant (Expected: REJECTED)

# 

# 1\. Click \*\*"Auto-fill Risky Profile"\*\* button

# 2\. Form auto-populates with:

# 

# &#x20;  | Field | Value |

# &#x20;  |-------|-------|

# &#x20;  | Gender | Male |

# &#x20;  | Age | 22 |

# &#x20;  | Family Status | Single |

# &#x20;  | Children | 3 |

# &#x20;  | Family Size | 4 |

# &#x20;  | Education | Lower Secondary |

# &#x20;  | Owns Car | No |

# &#x20;  | Owns Real Estate | No |

# &#x20;  | Housing | Rented Apartment |

# &#x20;  | Annual Income | $35,000 |

# &#x20;  | Income Type | Working |

# &#x20;  | Years Employed | 0.5 |

# &#x20;  | Occupation | Laborers |

# &#x20;  | All contact flags | Unchecked |

# 

# 3\. Click \*\*"Evaluate Applicant"\*\* button

# 

# \### ❌ Expected Result (Risky Profile):

# 

# ```

# ┌─────────────────────────────────────┐

# │          ❌ REJECTED                 │

# │                                     │

# │  AI Risk Rating Score: 399          │

# │  ████░░░░░░░░░░░░░░░░░░  (Low)     │

# │                                     │

# │  Approval Probability:  18.1%       │

# │  Rejection Probability:  81.9%      │

# │  Risk Tier:         High Risk       │

# │  Model Used:        Random Forest   │

# │                                     │

# │  Key Factors:                       │

# │  • Short tenure: 0.5 years (-)      │

# │  • Low income: $35,000 (-)          │

# │  • Age 22: young cohort risk (-)    │

# │  • Lower secondary education (-)    │

# │  • 3 children / high dependents (-) │

# └─────────────────────────────────────┘

# ```

# 

# \### 🗣️ Talking Points:

# > \*"Notice the system doesn't just say Approved or Rejected — it also shows a credit score from 300 to 850 (same range as FICO scoring), the exact probabilities, and a plain-English breakdown of WHY the decision was made. This is the explainability feature that makes the tool useful for human analysts."\*

# 

# \---

# 

# \## 👤 Step 4 — Demo: Customer Eligibility Self-Check

# 

# \*\*Click "Eligibility Check" in the sidebar.\*\*

# 

# \### What to show:

# 

# 1\. The introduction box at the top — note: \*"Does not run a hard inquiry"\*

# 

# 2\. Fill in \*\*Customer Profile\*\* (manually or just edit values):

# 

# &#x20;  | Field | Value |

# &#x20;  |-------|-------|

# &#x20;  | Annual Income | `95,000` |

# &#x20;  | Employment Length | `3` years |

# &#x20;  | Education | `Higher Education / College` |

# &#x20;  | Age | `29` |

# &#x20;  | Owns Property | `Yes, I own real estate` |

# &#x20;  | Owns Car | `No car owned` |

# 

# 3\. Click \*\*"Check Pre-Qualification"\*\*

# 

# \### ✅ Expected Result:

# 

# ```

# ┌─────────────────────────────────┐

# │   ✅ Pre-Qualification Confirmed │

# │   You are likely to be approved  │

# │                                  │

# │   Eligibility Score:  668        │

# │   ████████████░░░░░░            │

# │                                  │

# │  💡 Improvement Suggestions:    │

# │  • Stay employed 2+ years        │

# │  • Asset ownership boosts score  │

# └─────────────────────────────────┘

# ```

# 

# \### 🗣️ Talking Points:

# > \*"This tab simulates a customer-facing pre-qualification page. Banks use this to let customers self-screen before formally applying. It uses the same ML model underneath but only asks for basic inputs. The tips section is dynamically generated based on which risk factors the applicant scored low on."\*

# 

# \---

# 

# \## 🏛️ Step 5 — Demo: Compliance Batch Review

# 

# \*\*Click "Compliance Screening" in the sidebar.\*\*

# 

# \### What to show:

# 

# 1\. Read aloud the description panel:

# &#x20;  > \*"Compliance officers can screen multiple applicants simultaneously. The pipeline converts multi-class delinquency codes into binary risk labels automatically."\*

# 

# 2\. Click \*\*"Run Simulated Batch Screening"\*\* button

# 

# 3\. Wait \~2 seconds for results to populate

# 

# \### ✅ Expected Batch Output:

# 

# | Applicant Name | Age | Income | Score | Decision | Flag |

# |---|---|---|---|---|---|

# | Arthur Dent (Short Employment) | 31 | $95,000 | \~450 | Rejected | ⚠️ HIGH DELINQUENCY RISK |

# | Tricia McMillan (High Income) | 29 | $190,000 | \~740 | Approved | — |

# | Ford Prefect (Low Income, 3 Kids) | 24 | $42,000 | \~380 | Rejected | ⚠️ HIGH DELINQUENCY RISK |

# | Zaphod Beeblebrox (Pensioner) | 62 | $155,000 | \~560 | Rejected | ⚠️ HIGH DELINQUENCY RISK |

# | Marvin Android (Unemployed) | 45 | $38,000 | \~340 | Rejected | ⚠️ HIGH DELINQUENCY RISK |

# 

# \### 🗣️ Talking Points:

# > \*"In a real compliance scenario, this would process hundreds of files. The red flags are automatically raised for anyone the model classifies as high-risk. Notice the system correctly approved the high-income candidate and flagged everyone with short tenure or low income. The compliance officer can now focus manual review on flagged cases only."\*

# 

# \---

# 

# \## 🔌 Step 6 — Demo: API via Terminal (Technical Demonstration)

# 

# Open a \*\*second terminal\*\* while the Flask server is running in the first.

# 

# \### Test 1: Model Info API

# ```powershell

# .\\venv\\Scripts\\python -c "

# import urllib.request, json

# res = json.loads(urllib.request.urlopen('http://127.0.0.1:5000/api/model-info').read())

# print('Active Model:', res\['active\_model'])

# for name, m in res\['all\_metrics'].items():

# &#x20;   print(f'  {name}: AUC={m\[\\"ROC AUC\\"]:.4f}, Accuracy={m\[\\"Accuracy\\"]:.4f}')

# "

# ```

# 

# \*\*Expected output:\*\*

# ```

# Active Model: Random Forest

# &#x20; Decision Tree: AUC=0.8595, Accuracy=0.8175

# &#x20; Logistic Regression: AUC=0.8473, Accuracy=0.7750

# &#x20; Random Forest: AUC=0.8751, Accuracy=0.8175

# &#x20; XGBoost: AUC=0.8636, Accuracy=0.8150

# ```

# 

# \### Test 2: Approved Applicant Prediction

# ```powershell

# .\\venv\\Scripts\\python -c "

# import urllib.request, json

# data = {'income': 220000, 'years\_employed': 8, 'education': 'Higher education',

# &#x20;       'age': 42, 'own\_realty': 'Y', 'own\_car': 'Y', 'gender': 'F',

# &#x20;       'family\_status': 'Married', 'children': 0, 'fam\_members': 2,

# &#x20;       'housing': 'House / apartment', 'income\_type': 'Commercial associate',

# &#x20;       'occupation': 'Managers'}

# req = urllib.request.Request('http://127.0.0.1:5000/api/predict',

# &#x20;     data=json.dumps(data).encode(), headers={'Content-Type': 'application/json'})

# res = json.loads(urllib.request.urlopen(req).read())

# print('Decision:', res\['prediction'])

# print('Credit Score:', res\['credit\_score'])

# print('Approval Probability:', f\\"{res\['approval\_probability']\*100:.1f}%\\")

# print('Risk Level:', res\['risk\_level'])

# print('Model Used:', res\['model'])

# "

# ```

# 

# \*\*Expected output:\*\*

# ```

# Decision: Approved

# Credit Score: 810

# Approval Probability: 92.9%

# Risk Level: Low Risk

# Model Used: Random Forest

# ```

# 

# \### Test 3: Rejected Applicant Prediction

# ```powershell

# .\\venv\\Scripts\\python -c "

# import urllib.request, json

# data = {'income': 35000, 'years\_employed': 0.5, 'education': 'Lower secondary',

# &#x20;       'age': 22, 'own\_realty': 'N', 'own\_car': 'N', 'gender': 'M',

# &#x20;       'family\_status': 'Single / not married', 'children': 3, 'fam\_members': 4,

# &#x20;       'housing': 'Rented apartment', 'income\_type': 'Working',

# &#x20;       'occupation': 'Laborers'}

# req = urllib.request.Request('http://127.0.0.1:5000/api/predict',

# &#x20;     data=json.dumps(data).encode(), headers={'Content-Type': 'application/json'})

# res = json.loads(urllib.request.urlopen(req).read())

# print('Decision:', res\['prediction'])

# print('Credit Score:', res\['credit\_score'])

# print('Approval Probability:', f\\"{res\['approval\_probability']\*100:.1f}%\\")

# print('Risk Level:', res\['risk\_level'])

# "

# ```

# 

# \*\*Expected output:\*\*

# ```

# Decision: Rejected

# Credit Score: 399

# Approval Probability: 18.1%

# Risk Level: High Risk

# ```

# 

# \---

# 

# \## 📊 Step 7 — Show the Training Output (Model Pipeline Demo)

# 

# To demonstrate the ML pipeline live, you can re-run training in the second terminal:

# 

# ```powershell

# .\\venv\\Scripts\\python train.py

# ```

# 

# \*\*Expected training console output:\*\*

# ```

# Generating simulated credit card application and credit record data for 2000 clients...

# Simulated data successfully created and saved in the 'data' directory:

# &#x20; - application\_record.csv: (2000, 18) rows

# &#x20; - credit\_record.csv: (48169, 3) rows

# 

# Loading data...

# Loaded 2000 application records and 48169 credit records.

# 

# Performing feature engineering on credit history...

# Target label distribution:

# &#x20; 0 (Approved) : 68.05%

# &#x20; 1 (Rejected) : 31.95%

# 

# Merged dataset size: (2000, 19)

# Preprocessing demographic and financial attributes...

# Train set: (1600, 47), Test set: (400, 47)

# 

# Training classifiers...

# &#x20; Training Logistic Regression...

# &#x20;   ROC AUC: 0.8473 | F1: 0.6897 | Recall: 0.7813

# &#x20; Training Decision Tree...

# &#x20;   ROC AUC: 0.8595 | F1: 0.7591 | Recall: 0.8984

# &#x20; Training Random Forest...

# &#x20;   ROC AUC: 0.8751 | F1: 0.7525 | Recall: 0.8672

# &#x20; Training XGBoost...

# &#x20;   ROC AUC: 0.8636 | F1: 0.7319 | Recall: 0.7891

# 

# Model Comparison Table:

# &#x20;                    Accuracy  Precision    Recall  F1-Score   ROC AUC

# Logistic Regression    0.7750   0.617284  0.781250  0.689655  0.847283

# Decision Tree          0.8175   0.657143  0.898438  0.759076  0.859547

# Random Forest          0.8175   0.664671  0.867188  0.752542  0.875086

# XGBoost                0.8150   0.682432  0.789062  0.731884  0.863626

# 

# Best Model identified: Random Forest with ROC AUC = 0.8751

# Feature importance plot saved.

# Saved best model metadata to 'best\_model.pkl'.

# Training pipeline finished successfully.

# ```

# 

# \### 🗣️ Talking Points:

# > \*"This is the complete ML pipeline running end-to-end. It simulates realistic data, merges the application and payment records, engineers features, trains all four classifiers in parallel, compares them automatically, and serializes the winner. On Render.com cloud, this entire pipeline runs automatically during deployment."\*

# 

# \---

# 

# \## 🌐 Step 8 — Cloud Demo (If Deployed)

# 

# If you've deployed to Render.com, navigate to:

# ```

# https://credit-shield-ai.onrender.com

# ```

# 

# > ⚠️ \*\*Note:\*\* On free tier, first load after idle takes 30–60 seconds (cold start). Tell evaluators this in advance.

# 

# After wake-up, the app behaves identically to the local version.

# 

# \---

# 

# \## 🎤 Suggested Presentation Script (2–3 Minutes)

# 

# > \*"Good morning/afternoon. I've built Credit Shield AI — a fully automated credit card approval prediction system designed to help banks make faster, more consistent lending decisions.\*

# >

# > \*The system uses machine learning to analyze applicant profiles — including income, employment history, education, and family status — and predicts whether that person is likely to repay their credit card or default on payments.\*

# >

# > \*I trained four classification algorithms: Logistic Regression, Decision Tree, Random Forest, and XGBoost. After comparing them on ROC AUC, Precision, Recall, and F1-Score, Random Forest was selected as the best model with a ROC AUC of 0.875 — meaning it correctly distinguishes good from bad applicants 87.5% of the time across all thresholds.\*

# >

# > \*Let me show you the web application. \[Demonstrate Tabs 1–4] The dashboard gives analysts a complete model overview, an interactive screening form, a customer self-check tool, and a compliance batch reviewer that auto-flags high-risk accounts.\*

# >

# > \*The backend is a Flask REST API — I can query it from any system. \[Show terminal API call] Notice the response includes not just Approved or Rejected, but a credit score from 300 to 850, the probability values, the risk tier, and which model made the decision.\*

# >

# > \*The entire project is deployed on Render.com — the build command automatically trains all four models from scratch every time we push code to GitHub.\*

# >

# > \*Thank you — I'm happy to answer any technical questions."\*

# 

# \---

# 

# \## ❓ Common Q\&A for Evaluators

# 

# | Question | Answer |

# |----------|--------|

# | Why Random Forest over XGBoost? | Random Forest achieved higher ROC AUC (0.8751 vs 0.8636) and better recall (86.7% vs 78.9%), meaning it catches more actual bad applicants |

# | Why is recall more important than precision here? | Missing a bad applicant (false negative) is more costly to a bank than rejecting a good one (false positive) |

# | How was the binary label created? | Any applicant with a STATUS of 2, 3, 4, or 5 in their monthly payment history (60+ days past due) was labeled as high-risk = Rejected |

# | How does the credit score work? | `score = 300 + (approval\\\_probability × 550)` — mirrors the 300–850 FICO range |

# | How was class imbalance handled? | `class\\\_weight='balanced'` was set for sklearn models; `scale\\\_pos\\\_weight` was computed for XGBoost |

# | Can it handle real Kaggle data? | Yes — just replace the simulated CSVs with the real Kaggle `application\\\_record.csv` and `credit\\\_record.csv` files and rerun `train.py` |

# 

# \---

# 

# \*End of Demonstration Guide — Credit Shield AI\*

