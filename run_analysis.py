#!/usr/bin/env python3
"""
HR Attrition Analysis Pipeline
This script runs the complete analysis pipeline and generates the SQLite database.
"""

import pandas as pd
import numpy as np
import sqlite3
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

def load_and_clean_data():
    """Load and clean the HR attrition dataset"""
    print("Loading and cleaning data...")
    
    # Load the dataset
    df = pd.read_csv('data/WA_Fn-UseC_-HR-Employee-Attrition.csv')
    print(f"Dataset loaded: {df.shape[0]} employees, {df.shape[1]} features")
    
    # Convert categorical variables to numerical
    df_cleaned = df.copy()
    df_cleaned['Attrition'] = df_cleaned['Attrition'].map({'Yes': 1, 'No': 0})
    df_cleaned['OverTime'] = df_cleaned['OverTime'].map({'Yes': 1, 'No': 0})
    df_cleaned['Gender'] = df_cleaned['Gender'].map({'Male': 1, 'Female': 0})
    
    print("Data cleaning completed!")
    return df, df_cleaned

def calculate_key_metrics(df_cleaned):
    """Calculate key metrics for the analysis"""
    print("\nCalculating key metrics...")
    
    # Overall attrition rate
    overall_attrition_rate = df_cleaned['Attrition'].mean()
    print(f"Overall attrition rate: {overall_attrition_rate:.2%}")
    
    # Overtime impact
    overtime_attrition = df_cleaned.groupby('OverTime')['Attrition'].agg(['mean', 'count'])
    overtime_risk_ratio = overtime_attrition.loc[1, 'mean'] / overtime_attrition.loc[0, 'mean']
    print(f"Employees working overtime are {overtime_risk_ratio:.2f}x more likely to leave")
    
    # Job satisfaction impact
    low_satisfaction_mask = df_cleaned['JobSatisfaction'] <= 2
    high_satisfaction_mask = df_cleaned['JobSatisfaction'] >= 4
    satisfaction_risk_ratio = df_cleaned[low_satisfaction_mask]['Attrition'].mean() / df_cleaned[high_satisfaction_mask]['Attrition'].mean()
    print(f"Low job satisfaction employees are {satisfaction_risk_ratio:.2f}x more likely to leave")
    
    return {
        'overall_attrition_rate': overall_attrition_rate,
        'overtime_risk_ratio': overtime_risk_ratio,
        'satisfaction_risk_ratio': satisfaction_risk_ratio
    }

def create_sqlite_database(df_cleaned):
    """Create SQLite database with the cleaned data"""
    print("\nCreating SQLite database...")
    
    # Create database connection
    conn = sqlite3.connect('hr_data.db')
    
    # Save the cleaned DataFrame to SQL
    df_cleaned.to_sql('employee_data', conn, if_exists='replace', index=False)
    
    # Verify the data was saved correctly
    query_result = pd.read_sql_query("SELECT COUNT(*) as row_count FROM employee_data", conn)
    print(f"Database created successfully with {query_result['row_count'].iloc[0]} rows")
    
    # Close the connection
    conn.close()
    
    print("SQLite database 'hr_data.db' created successfully!")

def generate_summary_report(metrics):
    """Generate a summary report of key findings"""
    print("\n" + "="*50)
    print("HR ATTRITION ANALYSIS SUMMARY")
    print("="*50)
    print(f"1. Overall Attrition Rate: {metrics['overall_attrition_rate']:.2%}")
    print(f"2. Overtime Impact: {metrics['overtime_risk_ratio']:.2f}x higher risk")
    print(f"3. Job Satisfaction Impact: {metrics['satisfaction_risk_ratio']:.2f}x higher risk")
    print("4. Key Risk Factors Identified:")
    print("   - Employees working overtime")
    print("   - Low job satisfaction (≤2)")
    print("   - Poor work-life balance")
    print("   - Long tenure without promotion")
    print("5. Database Status: hr_data.db created successfully")
    print("6. Next Steps:")
    print("   - Run the Jupyter notebook for detailed analysis")
    print("   - Set up Power BI dashboard using the database")
    print("   - Implement retention strategies based on findings")
    print("="*50)

def main():
    """Main function to run the complete analysis pipeline"""
    print("HR Employee Attrition Analysis Pipeline")
    print("="*40)
    
    try:
        # Step 1: Load and clean data
        df, df_cleaned = load_and_clean_data()
        
        # Step 2: Calculate key metrics
        metrics = calculate_key_metrics(df_cleaned)
        
        # Step 3: Create SQLite database
        create_sqlite_database(df_cleaned)
        
        # Step 4: Generate summary report
        generate_summary_report(metrics)
        
        print("\n✅ Analysis pipeline completed successfully!")
        print("\n📊 To continue with detailed analysis:")
        print("   jupyter notebook notebooks/eda_and_modeling.ipynb")
        print("\n📈 To set up Power BI dashboard:")
        print("   Follow the guide in powerbi_dashboard/PowerBI_Setup_Guide.md")
        
    except Exception as e:
        print(f"❌ Error during analysis: {str(e)}")
        print("Please check that the dataset file exists in the data/ directory.")

if __name__ == "__main__":
    main() 