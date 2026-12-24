# HR Workforce & Attrition Analytics

## Executive summary
A workforce analytics portfolio case study using **2,200 simulated employee records**. The project explores workforce composition, hiring and exits, attrition patterns, salary distribution, overtime, satisfaction and department-level indicators.

> **Data provenance and ethics:** This dataset is entirely synthetic. It does not describe real employees or an actual employer. The project is for analytical demonstration, not for making employment decisions about individuals.

## Business questions
1. How does headcount change over the observation period?
2. Which departments and job levels have the highest observed attrition?
3. How do satisfaction and overtime relate descriptively to attrition?
4. How are salaries distributed across departments and job levels?
5. What are the hiring and termination trends?
6. Which aggregate workforce indicators could HR investigate further?

## Important analytical safeguards
- Attrition rate is defined as employees whose termination date falls within the reporting period divided by average monthly headcount in that period. The Python script calculates a simplified annual measure and monthly headcount series.
- Satisfaction and overtime relationships are descriptive, not causal.
- Do not use demographic attributes to recommend hiring, promotion, compensation or termination decisions.
- Small groups should be suppressed in real HR reporting to protect privacy. This synthetic project uses aggregate summaries only.
- Salary is synthetic annual gross salary in EUR; no bonus, benefits, part-time adjustment or country-specific pay context is modelled.

## Repository
- `employees.csv`: 2,200 synthetic employee records.
- `sql/`: schema and workforce analysis queries.
- `src/analyze.py`: data checks, monthly headcount, turnover and aggregate outputs.
- `docs/`: data dictionary, Excel/ Tableau guide, methodology and interview preparation.
- `outputs/`: generated when the Python script runs.

## Run on macOS
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/analyze.py
```
Import `employees.csv` into SQLite using `sql/01_schema.sql`, then execute `sql/02_workforce_analysis.sql`.

## CV wording (only after completing and validating)
**HR Workforce & Attrition Analytics | Excel, SQL, Python, Tableau**
- Analyzed 2,200 simulated employee records to examine workforce composition, headcount trends, attrition, salary distribution, overtime and satisfaction indicators.
- Created department-level workforce KPIs and an aggregate dashboard specification, documenting privacy, denominator and causal-inference limitations.

Do not describe the data as belonging to a real employer.
