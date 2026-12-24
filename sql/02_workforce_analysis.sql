-- Workforce snapshot at 2025-12-31
SELECT department,COUNT(*) AS headcount,
 ROUND(AVG(annual_salary_eur),0) AS avg_annual_salary_eur,
 ROUND(AVG(satisfaction_score),2) AS avg_satisfaction
FROM employees
WHERE hire_date<='2025-12-31'
 AND (termination_date IS NULL OR termination_date='' OR termination_date>'2025-12-31')
GROUP BY department ORDER BY headcount DESC;

-- Terminations during 2025 by department
SELECT department,COUNT(*) AS exits_2025
FROM employees
WHERE termination_date>='2025-01-01' AND termination_date<='2025-12-31'
GROUP BY department ORDER BY exits_2025 DESC;

-- Attrition count by department and overtime (descriptive)
SELECT department,overtime,COUNT(*) AS employees,
 SUM(CASE WHEN termination_date BETWEEN '2025-01-01' AND '2025-12-31' THEN 1 ELSE 0 END) AS exits_2025
FROM employees GROUP BY department,overtime ORDER BY department,overtime;

-- Salary distribution by job level
SELECT job_level,COUNT(*) AS employees,
 ROUND(AVG(annual_salary_eur),0) AS avg_salary_eur,
 ROUND(MIN(annual_salary_eur),0) AS min_salary_eur,
 ROUND(MAX(annual_salary_eur),0) AS max_salary_eur
FROM employees GROUP BY job_level ORDER BY avg_salary_eur;

-- Monthly headcount snapshots using hire/termination dates
WITH RECURSIVE months(month_start) AS (
 SELECT '2025-01-01'
 UNION ALL SELECT date(month_start,'+1 month') FROM months WHERE month_start<'2025-12-01'
)
SELECT month_start,
 SUM(CASE WHEN hire_date<=date(month_start,'start of month','+1 month','-1 day')
   AND (termination_date IS NULL OR termination_date='' OR termination_date>date(month_start,'start of month','+1 month','-1 day'))
   THEN 1 ELSE 0 END) AS month_end_headcount
FROM months CROSS JOIN employees GROUP BY month_start ORDER BY month_start;

-- Satisfaction band by exit status during 2025; descriptive only
SELECT CASE WHEN satisfaction_score<2.5 THEN 'Low (<2.5)'
            WHEN satisfaction_score<3.5 THEN 'Moderate (2.5-3.4)'
            ELSE 'Higher (3.5+)' END AS satisfaction_band,
 COUNT(*) AS employees,
 SUM(CASE WHEN termination_date BETWEEN '2025-01-01' AND '2025-12-31' THEN 1 ELSE 0 END) AS exits_2025
FROM employees GROUP BY satisfaction_band ORDER BY satisfaction_band;
