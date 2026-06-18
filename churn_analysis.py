import pandas as pd
import numpy as np

def analyze_customer_churn(file_path):
    # Load the customer dataset
    df = pd.read_csv(file_path)
    
    # 1. Feature Engineering based on 'The Leak Detector' framework
    # Check if a user hasn't logged in for 14 days or more
    df['inactive_14_days'] = df['days_since_last_login'] >= 14
    
    # Check if technical support issues or feature breaks occurred
    df['has_feature_breaks'] = df['support_tickets_count'] > 3
    
    # 2. Identify Churn Risk Patterns
    conditions = [
        (df['inactive_14_days'] == True),
        (df['has_feature_breaks'] == True) & (df['tenure_months'] < 3),
        (df['support_tickets_count'] > 5)
    ]
    
    # Flagging categories based on infographic traits
    choices = ['High Risk - Inactive', 'Critical Risk - Feature Breaks', 'High Risk - Poor Support Experience']
    df['churn_risk_reason'] = np.select(conditions, choices, default='Low Risk / Active')
    
    # 3. Mark predicted churned members
    df['predicted_churn'] = df['churn_risk_reason'].apply(lambda x: 1 if x != 'Low Risk / Active' else 0)
    
    # Generate summary stats for retention strategies
    summary = df['churn_risk_reason'].value_counts()
    print("--- Churn Analysis Summary ---")
    print(summary)
    
    return df

# Example of running the pipeline function
# df_analyzed = analyze_customer_churn("customer_data.csv")