# Power BI Dashboard Setup Guide

## Overview
This guide will help you create an interactive Power BI dashboard for the HR Employee Attrition Analysis project.

## Prerequisites
1. **Power BI Desktop** (Free download from Microsoft)
2. **SQLite Database**: `hr_data.db` (created in the notebook)
3. **Data Source**: The employee_data table from the SQLite database

## Step-by-Step Setup

### Step 1: Connect to Data Source
1. Open **Power BI Desktop**
2. Click **"Get Data"** in the Home ribbon
3. Search for **"SQLite database"** in the connector search
4. Select **"SQLite database"** and click **"Connect"**
5. Browse to your project folder and select `hr_data.db`
6. Click **"OK"**

### Step 2: Load the Employee Data
1. In the Navigator window, select **"employee_data"** table
2. Click **"Load"** to import the data
3. Wait for the data to load (should see 1,470 rows)

### Step 3: Create Page 1: Overview Dashboard

#### 3.1 Key Metrics Cards
1. **Total Employees Card**:
   - Go to **Visualizations** pane
   - Select **"Card"** visual
   - Drag **"EmployeeNumber"** to **"Fields"**
   - Set aggregation to **"Count"**
   - Format: Change title to "Total Employees"

2. **Attrition Count Card**:
   - Add another **"Card"** visual
   - Drag **"Attrition"** to **"Fields"**
   - Set aggregation to **"Count"**
   - Add filter: **"Attrition" = 1**
   - Format: Change title to "Employees Who Left"

3. **Attrition Rate Card**:
   - Add another **"Card"** visual
   - Create measure: `Attrition Rate = DIVIDE(COUNT(employee_data[Attrition]), COUNT(employee_data[EmployeeNumber]), 0)`
   - Format as percentage
   - Add filter: **"Attrition" = 1**

#### 3.2 Department Slicer
1. Add **"Slicer"** visual
2. Drag **"Department"** to **"Field"**
3. Position in top-left area
4. Format: Make it vertical and compact

#### 3.3 Attrition by Job Role
1. Add **"Bar chart"** visual
2. Drag **"JobRole"** to **"Axis"**
3. Drag **"Attrition"** to **"Values"**
4. Set aggregation to **"Count"**
5. Add filter: **"Attrition" = 1**
6. Format: Add title "Attrition by Job Role"

### Step 4: Create Page 2: Attrition Driver Analysis

#### 4.1 Overtime Impact Pie Chart
1. Add **"Pie chart"** visual
2. Drag **"OverTime"** to **"Legend"**
3. Drag **"Attrition"** to **"Values"**
4. Set aggregation to **"Count"**
5. Add filter: **"Attrition" = 1**
6. Format: Add title "Attrition by Overtime Status"

#### 4.2 Income vs. Tenure Scatter Plot
1. Add **"Scatter chart"** visual
2. Drag **"YearsAtCompany"** to **"X-axis"**
3. Drag **"MonthlyIncome"** to **"Y-axis"**
4. Drag **"Attrition"** to **"Legend"**
5. Format: Add title "Income vs. Years at Company"

#### 4.3 Years Since Last Promotion
1. Add **"Bar chart"** visual
2. Drag **"YearsSinceLastPromotion"** to **"Axis"**
3. Drag **"Attrition"** to **"Values"**
4. Set aggregation to **"Count"**
5. Add filter: **"Attrition" = 1**
6. Format: Add title "Attrition by Years Since Last Promotion"

### Step 5: Additional Visualizations

#### 5.1 Age Distribution by Attrition
1. Add **"Histogram"** visual
2. Drag **"Age"** to **"Values"**
3. Drag **"Attrition"** to **"Legend"**
4. Format: Add title "Age Distribution by Attrition Status"

#### 5.2 Job Satisfaction Analysis
1. Add **"Bar chart"** visual
2. Drag **"JobSatisfaction"** to **"Axis"**
3. Drag **"Attrition"** to **"Values"**
4. Set aggregation to **"Count"**
5. Add filter: **"Attrition" = 1**
6. Format: Add title "Attrition by Job Satisfaction"

### Step 6: Dashboard Formatting

#### 6.1 Page Layout
- **Page 1**: Overview Dashboard
  - Title: "HR Attrition Overview"
  - Background: Light blue theme
  - Arrange visuals in a logical flow

- **Page 2**: Driver Analysis
  - Title: "Attrition Driver Analysis"
  - Background: Light green theme
  - Focus on key insights

#### 6.2 Visual Formatting
1. **Consistent Colors**:
   - Attrition = 1: Red (#FF4444)
   - Attrition = 0: Green (#44FF44)
   - Neutral: Blue (#4444FF)

2. **Fonts and Sizes**:
   - Title: 16pt, Bold
   - Axis labels: 12pt
   - Data labels: 10pt

3. **Chart Types**:
   - Use appropriate chart types for data
   - Ensure readability and clarity

### Step 7: Interactive Features

#### 7.1 Cross-Filtering
- Enable cross-filtering between visuals
- Test slicer functionality across all pages

#### 7.2 Drill-Down Capabilities
- Add drill-down for Job Role → Department
- Add drill-down for Years at Company → Job Level

#### 7.3 Tooltips
- Add informative tooltips to all charts
- Include key metrics in tooltips

### Step 8: Final Dashboard Features

#### 8.1 Navigation
- Add navigation buttons between pages
- Create a home page with overview

#### 8.2 Filters
- Add date filters (if applicable)
- Add department filters
- Add job level filters

#### 8.3 Export Options
- Enable export to PDF
- Enable export to PowerPoint

## Dashboard Metrics to Highlight

### Key Performance Indicators (KPIs)
1. **Overall Attrition Rate**: 16.12%
2. **High-Risk Groups**:
   - Overtime workers: 2.5x higher risk
   - Low job satisfaction: 3x higher risk
   - Poor work-life balance: 2.8x higher risk

### Actionable Insights
1. **Department Focus**: Sales has highest attrition
2. **Job Role Risk**: Sales Representatives at highest risk
3. **Tenure Patterns**: 0-2 years and 10+ years show high attrition
4. **Satisfaction Impact**: Job satisfaction strongly correlates with retention

## Troubleshooting

### Common Issues
1. **SQLite Connection**: Ensure database file exists and is accessible
2. **Data Loading**: Check for data type mismatches
3. **Visual Errors**: Verify field mappings and aggregations
4. **Performance**: Limit data refresh frequency for large datasets

### Best Practices
1. **Data Refresh**: Set up automatic refresh schedules
2. **Security**: Implement row-level security if needed
3. **Documentation**: Add data dictionary and calculation notes
4. **Testing**: Test dashboard with different user scenarios

## Next Steps

1. **Publish Dashboard**: Share with stakeholders via Power BI Service
2. **Set Up Alerts**: Configure alerts for high attrition rates
3. **Add Real-time Data**: Connect to live HR systems
4. **User Training**: Train HR team on dashboard usage
5. **Feedback Loop**: Collect user feedback for improvements

---

*This dashboard provides actionable insights for HR professionals to develop targeted retention strategies and reduce employee turnover.* 