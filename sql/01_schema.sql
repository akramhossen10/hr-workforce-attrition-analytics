DROP TABLE IF EXISTS employees;
CREATE TABLE employees(
 employee_id TEXT PRIMARY KEY, hire_date TEXT NOT NULL, termination_date TEXT,
 department TEXT, job_level TEXT, age INTEGER, work_location TEXT,
 work_arrangement TEXT, overtime TEXT, satisfaction_score REAL,
 performance_rating INTEGER, annual_salary_eur REAL, employment_status TEXT);
CREATE INDEX idx_hr_hire ON employees(hire_date);
CREATE INDEX idx_hr_department ON employees(department);
CREATE INDEX idx_hr_termination ON employees(termination_date);
