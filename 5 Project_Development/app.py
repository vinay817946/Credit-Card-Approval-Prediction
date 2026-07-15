import os
import pickle
import traceback
import pandas as pd
import numpy as np
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Global model data holder
MODEL_DATA = None

def load_model_safely():
    global MODEL_DATA
    if MODEL_DATA is not None:
        return True
        
    model_path = 'best_model.pkl'
    if not os.path.exists(model_path):
        print("Model file not found. Running training pipeline first...")
        try:
            from train import run_training_pipeline
            run_training_pipeline()
        except Exception as e:
            print(f"Error training model: {e}")
            traceback.print_exc()
            return False
            
    if os.path.exists(model_path):
        try:
            with open(model_path, 'rb') as f:
                MODEL_DATA = pickle.load(f)
            print(f"Model loaded successfully: {MODEL_DATA['model_name']}")
            return True
        except Exception as e:
            print(f"Error loading model pickle: {e}")
            return False
    return False

@app.before_request
def initialize_app():
    # Only load model on active request to avoid blocking port binding
    load_model_safely()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/model-info', methods=['GET'])
def get_model_info():
    global MODEL_DATA
    if not load_model_safely():
        return jsonify({'status': 'error', 'message': 'Model is not trained or could not be loaded.'}), 500
        
    # Return metrics comparison and current active model details
    return jsonify({
        'status': 'success',
        'active_model': MODEL_DATA['model_name'],
        'all_metrics': MODEL_DATA['metrics'],
        'features': MODEL_DATA['feature_columns']
    })

@app.route('/api/predict', methods=['POST'])
def predict():
    global MODEL_DATA
    if not load_model_safely():
        return jsonify({'status': 'error', 'message': 'Model not available'}), 500
        
    try:
        data = request.json
        if not data:
            return jsonify({'status': 'error', 'message': 'No data provided'}), 400
            
        # Parse inputs
        # Numeric values
        children = int(data.get('children', 0))
        income = float(data.get('income', 100000))
        age = float(data.get('age', 35))
        years_employed = float(data.get('years_employed', 5))
        fam_members = float(data.get('fam_members', 2))
        
        # Binary variables
        gender = 1 if data.get('gender') == 'M' else 0
        own_car = 1 if data.get('own_car') == 'Y' else 0
        own_realty = 1 if data.get('own_realty') == 'Y' else 0
        
        work_phone = int(data.get('work_phone', 0))
        phone = int(data.get('phone', 0))
        email = int(data.get('email', 0))
        
        # Categorical variables
        income_type = data.get('income_type', 'Working')
        education = data.get('education', 'Secondary / secondary special')
        family_status = data.get('family_status', 'Married')
        housing = data.get('housing', 'House / apartment')
        occupation = data.get('occupation', 'Unknown')
        
        # Reconstruct inference DataFrame aligned with feature_columns
        feature_columns = MODEL_DATA['feature_columns']
        scaler = MODEL_DATA['scaler']
        model = MODEL_DATA['model']
        
        # Initialize inference row with float type to allow scaled float assignments
        inference_row = pd.Series(0.0, index=feature_columns)
        
        # Map values
        inference_row['CODE_GENDER'] = gender
        inference_row['FLAG_OWN_CAR'] = own_car
        inference_row['FLAG_OWN_REALTY'] = own_realty
        inference_row['FLAG_WORK_PHONE'] = work_phone
        inference_row['FLAG_PHONE'] = phone
        inference_row['FLAG_EMAIL'] = email
        
        # Numerical scaling
        raw_numeric = pd.DataFrame([{
            'CNT_CHILDREN': children,
            'AMT_INCOME_TOTAL': income,
            'AGE': age,
            'YEARS_EMPLOYED': years_employed,
            'CNT_FAM_MEMBERS': fam_members
        }])
        
        scaled_numeric = scaler.transform(raw_numeric[MODEL_DATA['numerical_columns']])
        
        for col_idx, col_name in enumerate(MODEL_DATA['numerical_columns']):
            inference_row[col_name] = scaled_numeric[0][col_idx]
            
        # One-Hot Encoding assignment
        # Categories: NAME_INCOME_TYPE, NAME_EDUCATION_TYPE, NAME_FAMILY_STATUS, NAME_HOUSING_TYPE, OCCUPATION_TYPE
        categories = {
            'NAME_INCOME_TYPE': income_type,
            'NAME_EDUCATION_TYPE': education,
            'NAME_FAMILY_STATUS': family_status,
            'NAME_HOUSING_TYPE': housing,
            'OCCUPATION_TYPE': occupation
        }
        
        for cat_col, val in categories.items():
            col_name = f"{cat_col}_{val}"
            if col_name in inference_row.index:
                inference_row[col_name] = 1
                
        # Reshape to 2D array for prediction
        X_infer = pd.DataFrame([inference_row])
        
        # Predict
        pred = model.predict(X_infer)[0]
        proba = model.predict_proba(X_infer)[0]
        
        # Target coding: 1 is reject (bad), 0 is approve (good)
        decision = "Rejected" if pred == 1 else "Approved"
        # Approval probability corresponds to status 0
        approval_prob = proba[0]
        rejection_prob = proba[1]

        # Calculate a simulated Credit Score (standard FICO equivalent 300 - 850) based on approved prob
        credit_score = int(300 + (approval_prob * 550))

        # Risk level determination
        if rejection_prob < 0.2:
            risk_level = "Low Risk"
        elif rejection_prob < 0.5:
            risk_level = "Medium Risk"
        else:
            risk_level = "High Risk"
            
        return jsonify({
            'status': 'success',
            'prediction': decision,
            'credit_score': credit_score,
            'risk_level': risk_level,
            'approval_probability': round(float(approval_prob), 4),
            'rejection_probability': round(float(rejection_prob), 4),
            'model': MODEL_DATA['model_name']
        })
        
    except Exception as e:
        print(f"Error predicting: {e}")
        traceback.print_exc()
        return jsonify({'status': 'error', 'message': str(e)}), 500

@app.route('/api/batch-screen', methods=['POST'])
def batch_screen():
    global MODEL_DATA
    if not load_model_safely():
        return jsonify({'status': 'error', 'message': 'Model not available'}), 500
        
    try:
        req_data = request.json
        applicants = req_data.get('applicants', [])
        if not applicants:
            return jsonify({'status': 'error', 'message': 'No applicants list provided'}), 400
            
        results = []
        feature_columns = MODEL_DATA['feature_columns']
        scaler = MODEL_DATA['scaler']
        model = MODEL_DATA['model']
        
        # We can process them in batch or single loop
        for app_idx, data in enumerate(applicants):
            # Initialize inference row with float type to allow scaled float assignments
            inference_row = pd.Series(0.0, index=feature_columns)
            
            # Extract attributes
            children = int(data.get('children', 0))
            income = float(data.get('income', 100000))
            age = float(data.get('age', 35))
            years_employed = float(data.get('years_employed', 5))
            fam_members = float(data.get('fam_members', 2))
            
            gender = 1 if data.get('gender') == 'M' else 0
            own_car = 1 if data.get('own_car') == 'Y' else 0
            own_realty = 1 if data.get('own_realty') == 'Y' else 0
            work_phone = int(data.get('work_phone', 0))
            phone = int(data.get('phone', 0))
            email = int(data.get('email', 0))
            
            income_type = data.get('income_type', 'Working')
            education = data.get('education', 'Secondary / secondary special')
            family_status = data.get('family_status', 'Married')
            housing = data.get('housing', 'House / apartment')
            occupation = data.get('occupation', 'Unknown')
            
            # Map values
            inference_row['CODE_GENDER'] = gender
            inference_row['FLAG_OWN_CAR'] = own_car
            inference_row['FLAG_OWN_REALTY'] = own_realty
            inference_row['FLAG_WORK_PHONE'] = work_phone
            inference_row['FLAG_PHONE'] = phone
            inference_row['FLAG_EMAIL'] = email
            
            # Scale numeric
            raw_numeric = pd.DataFrame([{
                'CNT_CHILDREN': children,
                'AMT_INCOME_TOTAL': income,
                'AGE': age,
                'YEARS_EMPLOYED': years_employed,
                'CNT_FAM_MEMBERS': fam_members
            }])
            scaled_numeric = scaler.transform(raw_numeric[MODEL_DATA['numerical_columns']])
            
            for col_idx, col_name in enumerate(MODEL_DATA['numerical_columns']):
                inference_row[col_name] = scaled_numeric[0][col_idx]
                
            categories = {
                'NAME_INCOME_TYPE': income_type,
                'NAME_EDUCATION_TYPE': education,
                'NAME_FAMILY_STATUS': family_status,
                'NAME_HOUSING_TYPE': housing,
                'OCCUPATION_TYPE': occupation
            }
            
            for cat_col, val in categories.items():
                col_name = f"{cat_col}_{val}"
                if col_name in inference_row.index:
                    inference_row[col_name] = 1
                    
            X_infer = pd.DataFrame([inference_row])
            pred = model.predict(X_infer)[0]
            proba = model.predict_proba(X_infer)[0]
            
            decision = "Rejected" if pred == 1 else "Approved"
            results.append({
                'name': data.get('name', f"Applicant #{app_idx+1}"),
                'prediction': decision,
                'score': int(300 + (proba[0] * 550)),
                'approval_prob': round(float(proba[0]), 4),
                'income': income,
                'age': age
            })
            
        return jsonify({
            'status': 'success',
            'results': results,
            'model': MODEL_DATA['model_name']
        })
        
    except Exception as e:
        print(f"Error in batch prediction: {e}")
        traceback.print_exc()
        return jsonify({'status': 'error', 'message': str(e)}), 500

if __name__ == '__main__':
    import os
    port = int(os.environ.get('PORT', 5000))
    # debug=False for production; gunicorn handles the serving on Render
    app.run(host='0.0.0.0', port=port, debug=False)

