# HR Analytics: Employee Attrition Dashboard

**Submitted by:** Aryan Shukla (Roll No. 15)
**Tools:** Python (pandas), Tableau

## Dataset
IBM HR Analytics Employee Attrition dataset (a sample dataset for HR analysis) taken from a public GitHub repository. It has 1,470 employees with details such as department, job role, monthly income, age, years of experience, overtime, job satisfaction and whether the employee left (attrition).

## Data cleaning
- Checked for duplicate rows and missing values (none found).
- Removed three columns that have the same value for every employee (EmployeeCount, Over18, StandardHours).
- Created an attrition flag (1 = left, 0 = stayed) and bands for experience, monthly income (quartiles) and years at company.

## KPIs
| KPI | Value |
|---|---|
| Employees | 1,470 |
| Attrition rate | 16.1% (237 employees left) |
| Retention rate | 83.9% |
| Average monthly income | 6,503 |
| Attrition among employees working overtime | 30.5% (10.4% without overtime) |

## Attrition by department and role
- Sales has the highest attrition (20.6%), followed by HR (19.0%) and Research & Development (13.8%).
- Sales Representatives leave the most (39.8%), then Laboratory Technicians (23.9%) and HR staff (23.1%).
- Research Directors (2.5%) and Managers (4.9%) leave the least.

## Salary and experience
- Employees in the lowest income quartile leave at 29.3%, compared to about 10% in the top two quartiles.
- Employees with 0 to 2 years of total experience leave at 43.9%, and those with 20+ years at only 7.7%.
- Employees in their first year at the company leave at 34.9%.
- People who left earned about 4,787 per month on average (6,833 for those who stayed), were younger (33.6 vs 37.6 years) and had spent fewer years at the company (5.1 vs 7.4).
- Single employees leave more (25.5%) than married (12.5%) or divorced (10.1%) employees.

## Correlation analysis
The correlation of each factor with the attrition flag was calculated (Pearson).
- Overtime has the strongest positive link with attrition (+0.25).
- Total working years (-0.17), job level (-0.17), monthly income (-0.16) and age (-0.16) have a negative link: more experience, seniority and pay go with lower attrition.
- Distance from home has a small positive link (+0.08).

These are correlations, not proof of cause. Also, all values are fairly small, so no single factor explains attrition alone.

## Suggestions for HR
1. Reduce overtime, or pay for it fairly, especially in Sales and Lab Technician roles.
2. Review pay for the lowest income quartile and for Sales Representatives.
3. Improve onboarding and mentoring in the first year and for people with less than 3 years of experience.
4. Create clear promotion paths, since higher job levels have lower attrition.
5. Run stay interviews in Sales and HR, the two departments with the highest attrition.

## Dashboard
The Tableau dashboard has six KPI cards and six charts: department pie, job role bars, correlation bars, experience vs salary heatmap, salary vs attrition bubble chart and attrition by years at company. Clicking a department slice filters the other charts.

## Files
- `HR_Analytics_Dashboard.twbx`: Tableau dashboard
- `hr_employee_data.csv`: original dataset
- `hr_cleaned.csv`: cleaned data
- `hr_analysis.py`: cleaning and correlation code (run it in the same folder as the original dataset)
