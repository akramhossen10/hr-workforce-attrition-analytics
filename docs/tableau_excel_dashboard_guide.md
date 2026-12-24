# Tableau / Excel Dashboard Guide

## Data model
Connect Tableau to `employees.csv`. Keep employee-level records in the source but publish only aggregate visualizations. In Excel, use Power Query to set date and numeric types, then create PivotTables by department and job level.

## Tableau calculated fields
**Exit During 2025**
```text
IF NOT ISNULL([termination_date])
AND [termination_date] >= #2025-01-01#
AND [termination_date] <= #2025-12-31#
THEN 1 ELSE 0 END
```
**Active at Year End**
```text
[hire_date] <= #2025-12-31#
AND (ISNULL([termination_date]) OR [termination_date] > #2025-12-31#)
```
**Average Salary**
```text
AVG([annual_salary_eur])
```
**Average Satisfaction**
```text
AVG([satisfaction_score])
```

## Dashboard layout
- KPI strip: Year-end Headcount, Average Monthly Headcount, 2025 Exits, Annual Attrition Rate, Average Satisfaction.
- Trend: month-end headcount line chart.
- Workforce mix: department and job-level headcount.
- Attrition: exits by department and overtime (aggregate only).
- Compensation: median and average salary by job level.
- Experience: average satisfaction by department.

Filters: department, job level, location, work arrangement. Avoid exposing individual-level salary or satisfaction records in published screenshots. Suppress small groups in real-world use.

## Denominator warning
Do not divide annual exits by year-end headcount and call it annual attrition. This project uses average monthly headcount as the denominator.
