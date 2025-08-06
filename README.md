# HR Employee Attrition Prediction Project

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-green.svg)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.0+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📊 Project Overview

This project analyzes employee attrition patterns using the IBM HR Analytics Employee Attrition dataset to help organizations understand and predict employee turnover. The goal is to identify key factors that contribute to employee attrition and build a predictive model to assist HR departments in retention strategies.

## 🎯 Business Problem

Employee attrition is a significant challenge for organizations, leading to:
- High recruitment and training costs
- Loss of institutional knowledge
- Decreased team morale and productivity
- Disruption in business operations

This project aims to:
1. Identify key factors driving employee attrition
2. Build a predictive model to forecast employee turnover
3. Provide actionable insights for HR retention strategies
4. Create interactive dashboards for data visualization

## 🛠️ Tech Stack

- **Python**: Core programming language for data analysis and modeling
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib & Seaborn**: Data visualization
- **Scikit-learn**: Machine learning algorithms
- **Jupyter Notebooks**: Interactive development and documentation
- **SQLite**: Data persistence and storage
- **Power BI**: Interactive dashboard creation

## 📁 Project Structure

```
HR_Attrition_Project/
├── data/
│   └── WA_Fn-UseC_-HR-Employee-Attrition.csv
├── notebooks/
│   └── eda_and_modeling.ipynb
├── powerbi_dashboard/
│   └── PowerBI_Setup_Guide.md
├── complete_analysis.py
├── run_analysis.py
├── requirements.txt
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/hr-attrition-prediction.git
   cd hr-attrition-prediction
   ```

2. **Create a virtual environment (recommended)**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Analysis

#### Option 1: Complete Analysis Script
```bash
python complete_analysis.py
```

This will run the entire analysis pipeline and generate:
- Statistical analysis results
- Model performance metrics
- SQLite database (`hr_data.db`)
- Visualization charts

#### Option 2: Jupyter Notebook
```bash
jupyter notebook notebooks/eda_and_modeling.ipynb
```

#### Option 3: Quick Analysis
```bash
python run_analysis.py
```

## 📊 Key Findings

### 1. Overall Attrition Rate
- **Attrition Rate**: 16.12% of employees left the company
- **Dataset Size**: 1,470 employees with 35 features

### 2. Critical Attrition Drivers
- **Overtime Impact**: Employees working overtime are **2.93x more likely** to leave the company
- **Job Satisfaction**: Employees with low job satisfaction (≤2) are **1.41x more likely** to leave
- **Work-Life Balance**: Poor work-life balance (≤2) correlates with higher turnover
- **Years at Company**: Employees with 0-2 years or 10+ years show higher attrition rates

### 3. Model Performance
- **Accuracy**: 85.37%
- **Precision**: 0.70 (for predicting employees who will leave)
- **Recall**: 0.15 (for identifying employees at risk)
- **F1-Score**: 0.25

### 4. Top Predictive Features
1. **YearsSinceLastPromotion** (highest impact)
2. **EnvironmentSatisfaction**
3. **OverTime** (Yes/No)
4. **StockOptionLevel**
5. **JobSatisfaction** (1-5 scale)
6. **NumCompaniesWorked**
7. **JobInvolvement**
8. **MaritalStatus**
9. **YearsWithCurrManager**
10. **WorkLifeBalance**

## 🔍 Data Analysis Process

### Phase 1: Data Acquisition
- Downloaded IBM HR Analytics Employee Attrition dataset
- Dataset contains 1,470 employees with 35 features
- Features include demographic, job-related, and satisfaction metrics

### Phase 2: Exploratory Data Analysis (EDA)
- **Data Cleaning**: Converted categorical variables to numerical format
- **Missing Values**: No missing values found in the dataset
- **Statistical Analysis**: 
  - Calculated overall attrition rate (16.12%)
  - Analyzed correlations between features and attrition
  - Identified overtime as a major attrition driver

### Phase 3: Predictive Modeling
- **Feature Engineering**: One-hot encoded categorical variables
- **Model Selection**: Logistic Regression (interpretable and effective)
- **Train-Test Split**: 80/20 split with stratification
- **Model Evaluation**: Comprehensive metrics including accuracy, precision, recall, and F1-score

### Phase 4: Data Persistence
- **SQLite Database**: Created `hr_data.db` with employee data
- **Table Structure**: `employee_data` table with all cleaned features
- **Data Integrity**: Verified data consistency and completeness

## 📈 Power BI Dashboard

The project includes a comprehensive Power BI dashboard setup guide in `powerbi_dashboard/PowerBI_Setup_Guide.md`.

### Dashboard Features
- **Page 1: Overview Dashboard**
  - Key metrics cards (Total Employees, Attrition Count, Attrition Rate)
  - Department slicer for filtering
  - Attrition by Job Role bar chart

- **Page 2: Attrition Driver Analysis**
  - Overtime impact pie chart
  - Income vs. Tenure scatter plot
  - Years since last promotion analysis

## 🎯 Business Insights & Recommendations

### High-Risk Employee Profiles
1. **Overtime Workers**: 2.93x higher attrition risk
2. **Low Job Satisfaction**: Employees with satisfaction ≤2
3. **Poor Work-Life Balance**: Employees with balance ≤2
4. **Recent Hires**: 0-2 years tenure
5. **Long-term Employees**: 10+ years without promotion

### Recommended Retention Strategies
1. **Overtime Management**: Implement better workload distribution
2. **Satisfaction Programs**: Regular employee satisfaction surveys and action plans
3. **Work-Life Balance**: Flexible work arrangements and wellness programs
4. **Career Development**: Clear promotion paths and skill development
5. **Early Intervention**: Identify at-risk employees using the predictive model

## 📋 Usage Examples

### Running the Complete Analysis
```python
# Run the full analysis pipeline
python complete_analysis.py
```

### Loading and Analyzing Data
```python
import pandas as pd
from complete_analysis import main

# Run analysis
main()
```

### Accessing the Database
```python
import sqlite3
import pandas as pd

# Connect to database
conn = sqlite3.connect('hr_data.db')
df = pd.read_sql_query("SELECT * FROM employee_data", conn)
conn.close()
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **IBM HR Analytics**: For providing the Employee Attrition dataset
- **Kaggle**: For hosting the dataset
- **Open Source Community**: For the amazing Python data science libraries

## 📞 Contact

For questions or collaboration opportunities, please reach out to the project maintainer.

---

**⭐ If you find this project helpful, please give it a star!**

*This project demonstrates end-to-end data science workflow from data acquisition to actionable business insights, making it an excellent portfolio piece for data science and HR analytics roles.* 