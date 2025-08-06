#!/usr/bin/env python3
"""
Complete HR Employee Attrition Analysis
This script performs the full analysis pipeline including EDA, modeling, and database creation.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
import sqlite3
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('default')
sns.set_palette("husl")

def main():
    print("="*60)
    print("HR EMPLOYEE ATTRITION COMPLETE ANALYSIS")
    print("="*60)
    
    # Step 1: Load and Explore Data
    print("\n1. Loading and exploring data...")
    df = pd.read_csv('data/WA_Fn-UseC_-HR-Employee-Attrition.csv')
    print(f"Dataset shape: {df.shape}")
    print(f"Number of features: {df.shape[1]}")
    print(f"Number of employees: {df.shape[0]}")
    
    # Display basic info
    print("\nDataset information:")
    print(f"Columns: {list(df.columns)}")
    print(f"Data types:\n{df.dtypes.value_counts()}")
    
    # Step 2: Data Cleaning
    print("\n2. Cleaning data...")
    df_cleaned = df.copy()
    
    # Convert categorical columns to numerical
    df_cleaned['Attrition'] = df_cleaned['Attrition'].map({'Yes': 1, 'No': 0})
    df_cleaned['OverTime'] = df_cleaned['OverTime'].map({'Yes': 1, 'No': 0})
    df_cleaned['Gender'] = df_cleaned['Gender'].map({'Male': 1, 'Female': 0})
    
    print("Categorical columns converted to numerical format:")
    print(f"Attrition: {df_cleaned['Attrition'].value_counts().to_dict()}")
    print(f"OverTime: {df_cleaned['OverTime'].value_counts().to_dict()}")
    print(f"Gender: {df_cleaned['Gender'].value_counts().to_dict()}")
    
    # Check for missing values
    missing_values = df_cleaned.isnull().sum()
    print(f"\nMissing values: {missing_values.sum()} total missing values")
    
    # Step 3: Statistical Analysis
    print("\n3. Performing statistical analysis...")
    
    # Calculate overall attrition rate
    overall_attrition_rate = df_cleaned['Attrition'].mean()
    print(f"Overall attrition rate: {overall_attrition_rate:.2%}")
    print(f"Number of employees who left: {df_cleaned['Attrition'].sum()}")
    print(f"Number of employees who stayed: {(df_cleaned['Attrition'] == 0).sum()}")
    
    # Analyze overtime impact
    overtime_attrition = df_cleaned.groupby('OverTime')['Attrition'].agg(['mean', 'count'])
    overtime_attrition.columns = ['Attrition_Rate', 'Employee_Count']
    print(f"\nAttrition rate by Overtime status:")
    print(overtime_attrition)
    
    overtime_risk_ratio = overtime_attrition.loc[1, 'Attrition_Rate'] / overtime_attrition.loc[0, 'Attrition_Rate']
    print(f"Employees working overtime are {overtime_risk_ratio:.2f}x more likely to leave the company.")
    
    # Analyze job satisfaction impact
    job_sat_attrition = df_cleaned.groupby('JobSatisfaction')['Attrition'].agg(['mean', 'count'])
    job_sat_attrition.columns = ['Attrition_Rate', 'Employee_Count']
    low_sat_risk = job_sat_attrition.loc[job_sat_attrition.index <= 2, 'Attrition_Rate'].mean()
    high_sat_risk = job_sat_attrition.loc[job_sat_attrition.index > 2, 'Attrition_Rate'].mean()
    job_sat_ratio = low_sat_risk / high_sat_risk
    print(f"Employees with low job satisfaction are {job_sat_ratio:.2f}x more likely to leave.")
    
    # Step 4: Create Visualizations
    print("\n4. Creating visualizations...")
    
    # Create a comprehensive visualization
    fig, axes = plt.subplots(2, 3, figsize=(18, 12))
    
    # 1. Attrition Count Plot
    attrition_counts = df_cleaned['Attrition'].value_counts()
    sns.countplot(data=df_cleaned, x='Attrition', ax=axes[0,0])
    axes[0,0].set_title('Employee Attrition Distribution')
    axes[0,0].set_xlabel('Attrition (0=Stayed, 1=Left)')
    axes[0,0].set_ylabel('Count')
    
    # Add count labels
    for i, v in enumerate(attrition_counts.values):
        axes[0,0].text(i, v + 10, str(v), ha='center', va='bottom')
    
    # 2. Age Distribution
    sns.histplot(data=df_cleaned, x='Age', bins=20, kde=True, ax=axes[0,1])
    axes[0,1].set_title('Age Distribution')
    axes[0,1].set_xlabel('Age')
    axes[0,1].set_ylabel('Frequency')
    
    # 3. Monthly Income Distribution
    sns.histplot(data=df_cleaned, x='MonthlyIncome', bins=20, kde=True, ax=axes[0,2])
    axes[0,2].set_title('Monthly Income Distribution')
    axes[0,2].set_xlabel('Monthly Income')
    axes[0,2].set_ylabel('Frequency')
    
    # 4. Monthly Income by Attrition
    sns.boxplot(data=df_cleaned, x='Attrition', y='MonthlyIncome', ax=axes[1,0])
    axes[1,0].set_title('Monthly Income by Attrition Status')
    axes[1,0].set_xlabel('Attrition (0=Stayed, 1=Left)')
    axes[1,0].set_ylabel('Monthly Income')
    
    # 5. Overtime vs Attrition
    overtime_attrition_cross = pd.crosstab(df_cleaned['OverTime'], df_cleaned['Attrition'], normalize='index')
    overtime_attrition_cross.plot(kind='bar', stacked=True, ax=axes[1,1])
    axes[1,1].set_title('Attrition Rate by Overtime Status')
    axes[1,1].set_xlabel('Overtime (0=No, 1=Yes)')
    axes[1,1].set_ylabel('Proportion')
    axes[1,1].legend(['Stayed', 'Left'])
    
    # 6. Years at Company by Attrition
    sns.boxplot(data=df_cleaned, x='Attrition', y='YearsAtCompany', ax=axes[1,2])
    axes[1,2].set_title('Years at Company by Attrition Status')
    axes[1,2].set_xlabel('Attrition (0=Stayed, 1=Left)')
    axes[1,2].set_ylabel('Years at Company')
    
    plt.tight_layout()
    plt.savefig('attrition_analysis_visualizations.png', dpi=300, bbox_inches='tight')
    print("Visualizations saved as 'attrition_analysis_visualizations.png'")
    
    # Step 5: Predictive Modeling
    print("\n5. Building predictive model...")
    
    # Feature preparation
    categorical_columns = df.select_dtypes(include=['object']).columns
    print(f"Categorical columns to encode: {list(categorical_columns)}")
    
    # Create dummy variables
    df_encoded = pd.get_dummies(df, columns=categorical_columns, drop_first=True)
    print(f"Original shape: {df.shape}")
    print(f"Encoded shape: {df_encoded.shape}")
    
    # Create feature matrix and target
    X = df_encoded.drop('Attrition_Yes', axis=1)
    y = df_cleaned['Attrition']
    
    print(f"Feature matrix X shape: {X.shape}")
    print(f"Target vector y shape: {y.shape}")
    print(f"Target distribution: {y.value_counts().to_dict()}")
    
    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
    
    print(f"Training set shape: {X_train.shape}")
    print(f"Testing set shape: {X_test.shape}")
    
    # Train model
    model = LogisticRegression(random_state=42, max_iter=1000)
    model.fit(X_train, y_train)
    print("Logistic Regression model trained successfully!")
    
    # Make predictions
    y_pred = model.predict(X_test)
    y_pred_proba = model.predict_proba(X_test)[:, 1]
    
    # Model evaluation
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\nModel Performance:")
    print(f"Accuracy: {accuracy:.4f} ({accuracy:.2%})")
    
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['Stayed', 'Left']))
    
    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    print(f"\nConfusion Matrix:")
    print(f"True Negatives (Correctly predicted stayed): {cm[0,0]}")
    print(f"False Positives (Incorrectly predicted left): {cm[0,1]}")
    print(f"False Negatives (Incorrectly predicted stayed): {cm[1,0]}")
    print(f"True Positives (Correctly predicted left): {cm[1,1]}")
    
    # Feature importance
    feature_importance = pd.DataFrame({
        'Feature': X.columns,
        'Coefficient': model.coef_[0]
    })
    feature_importance = feature_importance.sort_values('Coefficient', key=abs, ascending=False)
    
    print("\nTop 10 Most Important Features:")
    print(feature_importance.head(10))
    
    # Step 6: Create SQLite Database
    print("\n6. Creating SQLite database...")
    
    conn = sqlite3.connect('hr_data.db')
    df_cleaned.to_sql('employee_data', conn, if_exists='replace', index=False)
    
    print("Data successfully saved to SQLite database!")
    print(f"Table 'employee_data' created with {len(df_cleaned)} rows and {len(df_cleaned.columns)} columns")
    
    # Verify the data
    query_result = pd.read_sql_query("SELECT COUNT(*) as row_count FROM employee_data", conn)
    print(f"Verification - Number of rows in database: {query_result['row_count'].iloc[0]}")
    
    conn.close()
    
    # Step 7: Summary
    print("\n" + "="*60)
    print("ANALYSIS SUMMARY")
    print("="*60)
    print(f"1. Overall Attrition Rate: {overall_attrition_rate:.2%}")
    print(f"2. Model Accuracy: {accuracy:.2%}")
    print(f"3. Employees working overtime are {overtime_risk_ratio:.2f}x more likely to leave")
    print(f"4. Employees with low job satisfaction are {job_sat_ratio:.2f}x more likely to leave")
    print(f"5. Dataset contains {df.shape[0]} employees with {df.shape[1]} features")
    print(f"6. SQLite database 'hr_data.db' created successfully")
    print(f"7. Visualizations saved as 'attrition_analysis_visualizations.png'")
    print("="*60)
    
    print("\n✅ Complete analysis finished successfully!")
    print("\n📊 Next steps:")
    print("   - Open Power BI Desktop")
    print("   - Connect to 'hr_data.db' using SQLite connector")
    print("   - Follow the guide in powerbi_dashboard/PowerBI_Setup_Guide.md")
    print("   - Create interactive dashboard with the visualizations")

if __name__ == "__main__":
    main() 