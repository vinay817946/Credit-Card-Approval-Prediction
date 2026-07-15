import os
import pickle
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Non-interactive backend for server environment
import matplotlib.pyplot as plt

# Sklearn imports
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, roc_curve, classification_report

# Model imports
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
try:
    from xgboost import XGBClassifier
    HAS_XGBOOST = True
except ImportError:
    HAS_XGBOOST = False

# Import simulated data generator just in case
from data_generator import generate_data


def run_training_pipeline():
    # 1. Ensure simulated data exists
    if not os.path.exists('data/application_record.csv') or not os.path.exists('data/credit_record.csv'):
        generate_data()

    print("Loading data...")
    df_app = pd.read_csv('data/application_record.csv')
    df_credit = pd.read_csv('data/credit_record.csv')

    print(f"Loaded {df_app.shape[0]} application records and {df_credit.shape[0]} credit records.")

    # 2. Process Credit Records to create Binary Target Label
    # We want to identify high-risk accounts. 
    # Status codes: '0' (1-29 days), '1' (30-59 days), '2' (60-89 days), '3' (90-119 days), 
    # '4' (120-149 days), '5' (150+ days or write-off).
    # Multi-class payment status codes converted to binary labels:
    # Labeled as 1 (high-risk / reject) if the client has ever had status 2, 3, 4, or 5.
    # Labeled as 0 (low-risk / approve) otherwise.
    print("Performing feature engineering on credit history...")
    
    # Check for delinquent records (STATUS in ['2', '3', '4', '5'])
    df_credit['is_delinquent'] = df_credit['STATUS'].isin(['2', '3', '4', '5']).astype(int)
    
    # Group by ID and find if they ever had a delinquent month
    df_labels = df_credit.groupby('ID')['is_delinquent'].max().reset_index()
    df_labels.rename(columns={'is_delinquent': 'target'}, inplace=True)
    
    print(f"Target label distribution:\n{df_labels['target'].value_counts(normalize=True)}")

    # 3. Merge with Application Records
    # Merge inner so we only train on users with both demographic info and credit history
    df_merged = pd.merge(df_app, df_labels, on='ID', how='inner')
    print(f"Merged dataset size: {df_merged.shape}")

    # 4. Feature Engineering & Preprocessing
    print("Preprocessing demographic and financial attributes...")
    
    # Handle missing values in OCCUPATION_TYPE
    df_merged['OCCUPATION_TYPE'] = df_merged['OCCUPATION_TYPE'].fillna('Unknown')
    
    # Convert DAYS_BIRTH to positive AGE in years
    df_merged['AGE'] = np.abs(df_merged['DAYS_BIRTH']) / 365.25
    df_merged.drop(columns=['DAYS_BIRTH'], inplace=True)
    
    # Convert DAYS_EMPLOYED to positive YEARS_EMPLOYED (set positive values, meaning unemployed/pensioners, to 0)
    df_merged['YEARS_EMPLOYED'] = df_merged['DAYS_EMPLOYED'].apply(lambda x: 0 if x > 0 else np.abs(x) / 365.25)
    df_merged.drop(columns=['DAYS_EMPLOYED'], inplace=True)

    # Convert binary categoricals to 0/1
    df_merged['CODE_GENDER'] = df_merged['CODE_GENDER'].map({'M': 1, 'F': 0})
    df_merged['FLAG_OWN_CAR'] = df_merged['FLAG_OWN_CAR'].map({'Y': 1, 'N': 0})
    df_merged['FLAG_OWN_REALTY'] = df_merged['FLAG_OWN_REALTY'].map({'Y': 1, 'N': 0})

    # Drop ID and FLAG_MOBIL (always 1)
    df_merged.drop(columns=['ID', 'FLAG_MOBIL'], inplace=True)

    # Features and Target split
    X = df_merged.drop(columns=['target'])
    y = df_merged['target']

    # One-Hot Encoding for categorical variables
    categorical_cols = ['NAME_INCOME_TYPE', 'NAME_EDUCATION_TYPE', 'NAME_FAMILY_STATUS', 'NAME_HOUSING_TYPE', 'OCCUPATION_TYPE']
    numerical_cols = ['CNT_CHILDREN', 'AMT_INCOME_TOTAL', 'AGE', 'YEARS_EMPLOYED', 'CNT_FAM_MEMBERS']

    X = pd.get_dummies(X, columns=categorical_cols, drop_first=False)

    # Split into train and test sets (80/20) with stratification
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    print(f"Train set: {X_train.shape}, Test set: {X_test.shape}")

    # Standardize numerical columns
    scaler = StandardScaler()
    
    # Re-align index for assignment
    X_train_scaled = X_train.copy()
    X_test_scaled = X_test.copy()
    
    X_train_scaled[numerical_cols] = scaler.fit_transform(X_train[numerical_cols])
    X_test_scaled[numerical_cols] = scaler.transform(X_test[numerical_cols])

    # Convert boolean One-Hot columns to integer 0/1 (in case pandas get_dummies outputs bool)
    for col in X_train_scaled.columns:
        if X_train_scaled[col].dtype == bool:
            X_train_scaled[col] = X_train_scaled[col].astype(int)
            X_test_scaled[col] = X_test_scaled[col].astype(int)

    # 5. Model Training & Evaluation
    print("Training classifiers...")

    models = {
        'Logistic Regression': LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42),
        'Decision Tree': DecisionTreeClassifier(class_weight='balanced', max_depth=5, random_state=42),
        'Random Forest': RandomForestClassifier(class_weight='balanced', n_estimators=100, max_depth=8, random_state=42),
    }

    if HAS_XGBOOST:
        # Calculate class weight ratio for XGBoost (sum of negative cases / sum of positive cases)
        pos_weight = (len(y_train) - sum(y_train)) / sum(y_train)
        models['XGBoost'] = XGBClassifier(scale_pos_weight=pos_weight, max_depth=5, n_estimators=100, learning_rate=0.1, random_state=42, eval_metric='logloss')
    else:
        print("XGBoost is not installed. Training will proceed with Logistic Regression, Decision Tree, and Random Forest.")


    metrics = {}
    roc_curves = {}

    plt.figure(figsize=(10, 8))

    for name, model in models.items():
        print(f"  Training {name}...")
        model.fit(X_train_scaled, y_train)
        
        # Predictions
        y_pred = model.predict(X_test_scaled)
        y_prob = model.predict_proba(X_test_scaled)[:, 1]
        
        # Evaluate
        acc = accuracy_score(y_test, y_pred)
        prec = precision_score(y_test, y_pred)
        rec = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        auc = roc_auc_score(y_test, y_prob)
        
        metrics[name] = {
            'Accuracy': acc,
            'Precision': prec,
            'Recall': rec,
            'F1-Score': f1,
            'ROC AUC': auc
        }

        print(f"    ROC AUC: {auc:.4f} | F1: {f1:.4f} | Recall: {rec:.4f}")
        
        # Save curve data
        fpr, tpr, _ = roc_curve(y_test, y_prob)
        roc_curves[name] = (fpr, tpr, auc)
        plt.plot(fpr, tpr, label=f'{name} (AUC = {auc:.3f})')

    # Complete ROC Plot
    plt.plot([0, 1], [0, 1], 'k--', label='Random Guess')
    plt.xlabel('False Positive Rate')
    plt.ylabel('True Positive Rate')
    plt.title('ROC Curve Comparison')
    plt.legend(loc='lower right')
    os.makedirs('static/images', exist_ok=True)
    plt.savefig('static/images/roc_comparison.png', dpi=150, bbox_inches='tight')
    plt.close()

    # Create Comparison DataFrame
    df_metrics = pd.DataFrame(metrics).T
    print("\nModel Comparison Table:")
    print(df_metrics.to_string())

    # Find the best model based on ROC AUC
    best_model_name = df_metrics['ROC AUC'].idxmax()
    best_model = models[best_model_name]
    print(f"\nBest Model identified: {best_model_name} with ROC AUC = {df_metrics.loc[best_model_name, 'ROC AUC']:.4f}")

    # Generate Feature Importance for the best model (using Random Forest or XGBoost, else Decision Tree)
    if hasattr(best_model, 'feature_importances_'):
        importances = best_model.feature_importances_
        feature_names = X.columns
        df_importance = pd.DataFrame({'Feature': feature_names, 'Importance': importances})
        df_importance = df_importance.sort_values(by='Importance', ascending=False).head(15)

        # Plot feature importance
        plt.figure(figsize=(10, 6))
        plt.barh(df_importance['Feature'][::-1], df_importance['Importance'][::-1], color='dodgerblue')
        plt.xlabel('Relative Importance')
        plt.title(f'Top 15 Feature Importances ({best_model_name})')
        plt.savefig('static/images/feature_importance.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("Feature importance plot saved.")
    else:
        # For Logistic Regression, plot coefficients
        coefs = best_model.coef_[0]
        feature_names = X.columns
        df_coefs = pd.DataFrame({'Feature': feature_names, 'Coefficient': coefs, 'AbsCoef': np.abs(coefs)})
        df_coefs = df_coefs.sort_values(by='AbsCoef', ascending=False).head(15)
        
        plt.figure(figsize=(10, 6))
        colors = ['crimson' if c < 0 else 'forestgreen' for c in df_coefs['Coefficient'][::-1]]
        plt.barh(df_coefs['Feature'][::-1], df_coefs['Coefficient'][::-1], color=colors)
        plt.xlabel('Coefficient Value (Green=Positive/Risk, Red=Negative/Safety)')
        plt.title('Top 15 Feature Coefficients (Logistic Regression)')
        plt.savefig('static/images/feature_importance.png', dpi=150, bbox_inches='tight')
        plt.close()
        print("Feature coefficient plot saved.")

    # Save Model Artifact
    model_data = {
        'model': best_model,
        'model_name': best_model_name,
        'scaler': scaler,
        'feature_columns': list(X.columns),
        'categorical_columns': categorical_cols,
        'numerical_columns': numerical_cols,
        'metrics': metrics
    }

    with open('best_model.pkl', 'wb') as f:
        pickle.dump(model_data, f)
    
    print("Saved best model metadata to 'best_model.pkl'.")
    print("Training pipeline finished successfully.")

if __name__ == '__main__':
    run_training_pipeline()
