# Data dictionary and metric definitions

## employees.csv
- `employee_id`: synthetic unique employee key.
- `hire_date`: start date.
- `termination_date`: exit date; blank means no recorded termination by the observation cutoff.
- `department`, `job_level`: synthetic organizational attributes.
- `age`: synthetic age.
- `work_location`, `work_arrangement`: synthetic location/working pattern.
- `overtime`: synthetic Yes/No indicator.
- `satisfaction_score`: synthetic survey score from 1 to 5.
- `performance_rating`: synthetic rating from 1 to 5.
- `annual_salary_eur`: simulated annual gross salary in EUR.
- `employment_status`: Active or Former as of the dataset cutoff.

## Metrics
- Month-end headcount: hired on or before month end and not terminated on or before that date.
- Average monthly headcount: arithmetic mean of the 12 month-end snapshots in 2025.
- 2025 exits: termination date between 2025-01-01 and 2025-12-31 inclusive.
- Annual attrition rate: 2025 exits divided by average monthly headcount × 100.

## Limitations and responsible use
Synthetic data only. Satisfaction, overtime and attrition associations are descriptive and not causal. Do not infer individual employee risk or use demographic attributes to make employment decisions. Real HR dashboards require access controls, lawful basis, minimization, aggregation and small-cell suppression.
