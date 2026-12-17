import pandas as pd

raw = pd.read_csv('hr_employee_data.csv')

# 1. Cleaning
df = raw.drop_duplicates().dropna()
df = df.drop(columns=['EmployeeCount', 'Over18', 'StandardHours'])   # same value for every employee
df['Attrition Flag'] = (df['Attrition'] == 'Yes').astype(int)
df['Experience Band'] = pd.cut(df['TotalWorkingYears'], [-1, 2, 5, 10, 20, 100],
                               labels=['1) 0-2 yrs', '2) 3-5 yrs', '3) 6-10 yrs', '4) 11-20 yrs', '5) 20+ yrs']).astype(str)
df['Income Band'] = pd.qcut(df['MonthlyIncome'], 4, labels=['1) Low', '2) Lower-mid', '3) Upper-mid', '4) High']).astype(str)
df['Tenure Band'] = pd.cut(df['YearsAtCompany'], [-1, 1, 3, 5, 10, 100],
                           labels=['1) 0-1 yrs', '2) 2-3 yrs', '3) 4-5 yrs', '4) 6-10 yrs', '5) 10+ yrs']).astype(str)
df['OverTime Flag'] = (df['OverTime'] == 'Yes').astype(int)
df.to_csv('hr_cleaned.csv', index=False)

# 2. Correlation of each factor with attrition
factors = {'Age': 'Age', 'Monthly Income': 'MonthlyIncome', 'Total Working Years': 'TotalWorkingYears',
           'Years at Company': 'YearsAtCompany', 'Years with Current Manager': 'YearsWithCurrManager',
           'Years since Promotion': 'YearsSinceLastPromotion', 'Job Level': 'JobLevel',
           'Stock Option Level': 'StockOptionLevel', 'Job Satisfaction': 'JobSatisfaction',
           'Environment Satisfaction': 'EnvironmentSatisfaction', 'Work-Life Balance': 'WorkLifeBalance',
           'Distance from Home': 'DistanceFromHome', 'Companies Worked': 'NumCompaniesWorked', 'Overtime': 'OverTime Flag'}
corr = {k: round(df[v].corr(df['Attrition Flag']), 3) for k, v in factors.items()}

# 3. One row per employee per factor (used by the Tableau dashboard)
parts = []
for k, c in corr.items():
    p = df.copy(); p['Factor'] = k; p['Factor Correlation'] = c
    parts.append(p)
pd.concat(parts).to_csv('hr_dashboard_data.csv', index=False)

print('rows', len(raw), '->', len(df), 'attrition', round(df['Attrition Flag'].mean(), 4))
print(sorted(corr.items(), key=lambda x: x[1]))
for g in ['Department', 'JobRole', 'OverTime', 'Income Band', 'Experience Band', 'Tenure Band', 'MaritalStatus']:
    print(df.groupby(g)['Attrition Flag'].agg(['mean', 'sum', 'count']).round(3).to_string())
print(df.groupby('Attrition')[['MonthlyIncome', 'YearsAtCompany', 'Age']].mean().round(1))
