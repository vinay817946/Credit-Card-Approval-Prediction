import os
import numpy as np
import pandas as pd

def generate_data(num_applicants=2000, seed=42):
    np.random.seed(seed)
    print(f"Generating simulated credit card application and credit record data for {num_applicants} clients...")

    # Unique IDs
    ids = np.random.choice(np.arange(5000000, 5200000), size=num_applicants, replace=False)

    # 1. Demographic & financial features
    gender = np.random.choice(['M', 'F'], size=num_applicants, p=[0.38, 0.62])
    own_car = np.random.choice(['Y', 'N'], size=num_applicants, p=[0.35, 0.65])
    own_realty = np.random.choice(['Y', 'N'], size=num_applicants, p=[0.67, 0.33])
    
    # Children
    children = np.random.choice([0, 1, 2, 3], size=num_applicants, p=[0.70, 0.20, 0.08, 0.02])

    # Income types
    income_types = ['Working', 'Commercial associate', 'Pensioner', 'State servant', 'Student']
    income_type = np.random.choice(income_types, size=num_applicants, p=[0.51, 0.23, 0.17, 0.089, 0.001])


    # Education
    education_levels = [
        'Secondary / secondary special', 
        'Higher education', 
        'Incomplete higher', 
        'Lower secondary', 
        'Academic degree'
    ]
    education = np.random.choice(education_levels, size=num_applicants, p=[0.68, 0.27, 0.035, 0.014, 0.001])

    # Family status
    family_statuses = ['Married', 'Single / not married', 'Civil marriage', 'Separated', 'Widow']
    family_status = np.random.choice(family_statuses, size=num_applicants, p=[0.69, 0.13, 0.08, 0.06, 0.04])

    # Housing type
    housing_types = ['House / apartment', 'With parents', 'Municipal apartment', 'Rented apartment', 'Office apartment', 'Co-op apartment']
    housing = np.random.choice(housing_types, size=num_applicants, p=[0.89, 0.04, 0.03, 0.02, 0.01, 0.01])

    # Age and Employment
    age_years = np.random.randint(21, 66, size=num_applicants)
    days_birth = - (age_years * 365 + np.random.randint(0, 365, size=num_applicants))

    days_employed = []
    occupation = []
    
    # Occupation pools by income/education levels
    high_skill_occ = ['Managers', 'Core staff', 'IT staff', 'Accountants', 'High skill tech staff']
    mid_skill_occ = ['Sales staff', 'Drivers', 'Clerical staff', 'Medicine staff', 'Private service staff']
    low_skill_occ = ['Laborers', 'Security staff', 'Cleaning staff', 'Cooking staff', 'Low-skill Laborers']
    
    for i in range(num_applicants):
        inc_t = income_type[i]
        edu_t = education[i]
        age = age_years[i]
        
        # If Pensioner, mostly positive DAYS_EMPLOYED = 365243 (or unemployed)
        if inc_t == 'Pensioner':
            days_employed.append(365243)
            occupation.append(np.nan)
        else:
            # Employment must be less than (Age - 18)
            max_work_years = max(1, age - 18)
            work_years = np.random.randint(0, max_work_years) + np.random.rand()
            days_employed.append(int(- (work_years * 365)))
            
            # Select occupation based on education
            if 'Higher education' in edu_t or 'Academic degree' in edu_t:
                occ_pool = high_skill_occ + mid_skill_occ
                occ_p = [0.45, 0.25, 0.05, 0.15, 0.10]
                occupation.append(np.random.choice(high_skill_occ, p=[0.3, 0.3, 0.1, 0.2, 0.1]))
            elif 'Incomplete higher' in edu_t:
                occupation.append(np.random.choice(mid_skill_occ))
            else:
                # Secondary or lower
                if np.random.rand() < 0.3:
                    occupation.append(np.random.choice(low_skill_occ))
                else:
                    occupation.append(np.random.choice(mid_skill_occ))

    days_employed = np.array(days_employed)

    # Base income generation depending on education and income type
    base_income = []
    for i in range(num_applicants):
        edu = education[i]
        inc_t = income_type[i]
        
        inc = 100000.0  # fallback base
        if edu == 'Higher education' or edu == 'Academic degree':
            inc = np.random.normal(250000, 70000)
        elif edu == 'Incomplete higher':
            inc = np.random.normal(160000, 45000)
        elif edu == 'Secondary / secondary special':
            inc = np.random.normal(130000, 35000)
        else: # Lower secondary
            inc = np.random.normal(95000, 20000)
            
        if inc_t == 'Commercial associate':
            inc *= 1.2
        elif inc_t == 'Pensioner':
            inc *= 0.7
        elif inc_t == 'State servant':
            inc *= 1.05
            
        base_income.append(max(30000.0, inc))

    income = np.array(base_income).round(1)

    # Flags
    flag_mobil = np.ones(num_applicants, dtype=int)
    flag_work_phone = np.random.choice([0, 1], size=num_applicants, p=[0.8, 0.2])
    flag_phone = np.random.choice([0, 1], size=num_applicants, p=[0.7, 0.3])
    flag_email = np.random.choice([0, 1], size=num_applicants, p=[0.9, 0.1])

    # Family members
    fam_members = []
    for i in range(num_applicants):
        status = family_status[i]
        kids = children[i]
        if status in ['Married', 'Civil marriage']:
            fam_members.append(2 + kids)
        else:
            fam_members.append(1 + kids)
    fam_members = np.array(fam_members, dtype=float)

    # Create application DataFrame
    df_app = pd.DataFrame({
        'ID': ids,
        'CODE_GENDER': gender,
        'FLAG_OWN_CAR': own_car,
        'FLAG_OWN_REALTY': own_realty,
        'CNT_CHILDREN': children,
        'AMT_INCOME_TOTAL': income,
        'NAME_INCOME_TYPE': income_type,
        'NAME_EDUCATION_TYPE': education,
        'NAME_FAMILY_STATUS': family_status,
        'NAME_HOUSING_TYPE': housing,
        'DAYS_BIRTH': days_birth,
        'DAYS_EMPLOYED': days_employed,
        'FLAG_MOBIL': flag_mobil,
        'FLAG_WORK_PHONE': flag_work_phone,
        'FLAG_PHONE': flag_phone,
        'FLAG_EMAIL': flag_email,
        'OCCUPATION_TYPE': occupation,
        'CNT_FAM_MEMBERS': fam_members
    })

    # 2. Credit records month-by-month history with correlated risk
    # Calculate a risk score for each applicant to determine their delinquency probability
    credit_records = []
    
    for i in range(num_applicants):
        cli_id = ids[i]
        inc = income[i]
        edu = education[i]
        inc_t = income_type[i]
        kids = children[i]
        age = age_years[i]
        
        # Base risk level from 0 to 10
        risk = 4.0
        
        # Income effect
        if inc < 80000:
            risk += 3.0
        elif inc < 120000:
            risk += 1.5
        elif inc > 250000:
            risk -= 2.0
            
        # Education effect
        if edu in ['Secondary / secondary special', 'Lower secondary']:
            risk += 1.5
        elif edu == 'Higher education':
            risk -= 1.5
            
        # Dependents
        if kids > 2:
            risk += 1.5
            
        # Age
        if age < 30:
            risk += 1.0
        elif age > 50:
            risk -= 1.0
            
        # Employed duration
        if inc_t != 'Pensioner':
            work_days = abs(days_employed[i])
            if work_days < 365:
                risk += 2.0
            elif work_days > 365 * 5:
                risk -= 1.5
        else:
            # Pensioners - usually low income but stable
            risk += 0.5

        # Normalize risk to probability of delinquency
        # Higher risk -> higher chance of STATUS 1, 2, 3, 4, 5
        risk = max(1.0, min(10.0, risk))
        
        # Determine history length: 12 to 36 months
        history_len = np.random.randint(12, 37)
        
        # Status pool probabilities based on risk
        # Status values: C, X, 0, 1, 2, 3, 4, 5
        # C = closed loan, X = no loan/no debt, 0 = 1-29 days past due, 1 = 30-59 days past due
        # 2 = 60-89 days past due, 3 = 90-119 days, 4 = 120-149 days, 5 = 150+ days / bad debt
        if risk >= 7.0:
            # High risk: 10% chance of extreme default (2,3,4,5), 20% past due (1), 40% short past due (0), 30% clean (C, X)
            probs = [0.15, 0.15, 0.40, 0.20, 0.04, 0.03, 0.02, 0.01]
        elif risk >= 4.5:
            # Medium risk: 3% chance of default (2,3,4,5), 12% past due (1), 45% short past due (0), 40% clean (C, X)
            probs = [0.20, 0.20, 0.45, 0.12, 0.015, 0.01, 0.003, 0.002]
        else:
            # Low risk: 0.2% chance of default (2,3,4,5), 3% past due (1), 30% short past due (0), 66.8% clean (C, X)
            probs = [0.35, 0.35, 0.27, 0.028, 0.001, 0.0005, 0.0003, 0.0002]
            
        # Normalize probabilities
        probs = np.array(probs) / sum(probs)
        
        states = ['C', 'X', '0', '1', '2', '3', '4', '5']
        
        # Generate monthly sequence
        # We model monthly status. Usually loans are C, X, or 0, and occasionally transition to 1-5.
        # We will sample with transition logic: if they are 1, they are more likely to return to 0 or go to 2.
        # For simplicity, we sample mostly with some random walk or weighted choice.
        # Let's generate a sequence:
        curr_state = np.random.choice(states, p=probs)
        for m in range(history_len):
            month = -m
            # Transition rules
            if curr_state in ['2', '3', '4']:
                # If they were already in default, they either continue to worsen, pay back to 0/1, or write off (5)
                curr_state = np.random.choice(states, p=[0.05, 0.05, 0.20, 0.20, 0.20, 0.15, 0.10, 0.05])
            elif curr_state == '5':
                # If in write-off, they stay or close
                curr_state = np.random.choice(['5', 'C'], p=[0.9, 0.1])
            else:
                curr_state = np.random.choice(states, p=probs)
                
            credit_records.append({
                'ID': cli_id,
                'MONTHS_BALANCE': month,
                'STATUS': curr_state
            })
            
    df_credit = pd.DataFrame(credit_records)

    # Save to disk
    os.makedirs('data', exist_ok=True)
    df_app.to_csv('data/application_record.csv', index=False)
    df_credit.to_csv('data/credit_record.csv', index=False)
    
    print("Simulated data successfully created and saved in the 'data' directory:")
    print(f"  - application_record.csv: {df_app.shape} rows")
    print(f"  - credit_record.csv: {df_credit.shape} rows")

if __name__ == '__main__':
    generate_data()
