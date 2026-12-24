from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"outputs"; CHARTS=OUT/"charts"
CHARTS.mkdir(parents=True,exist_ok=True)
df=pd.read_csv(ROOT/"employees.csv",parse_dates=["hire_date","termination_date"])
AS_OF=pd.Timestamp("2025-12-31")
PERIOD_START=pd.Timestamp("2025-01-01")

# Quality checks
assert df.employee_id.is_unique
assert df.annual_salary_eur.gt(0).all()
assert df.satisfaction_score.between(1,5).all()
assert df.performance_rating.between(1,5).all()
assert (df.termination_date.isna() | (df.termination_date>=df.hire_date)).all()

# Build month-end headcount snapshots for 2025.
months=pd.date_range("2025-01-31","2025-12-31",freq="ME")
snapshots=[]
for month_end in months:
    active=(df.hire_date.le(month_end) & (df.termination_date.isna() | df.termination_date.gt(month_end)))
    snapshots.append({"month_end":month_end.date().isoformat(),"headcount":int(active.sum())})
headcount=pd.DataFrame(snapshots)
headcount.to_csv(OUT/"monthly_headcount.csv",index=False)

exits=df[df.termination_date.between(PERIOD_START,AS_OF)]
avg_hc=headcount.headcount.mean()
annual_attrition=(len(exits)/avg_hc*100) if avg_hc else 0
kpis=pd.DataFrame([{
 "headcount_at_year_end":int(headcount.iloc[-1].headcount),
 "average_monthly_headcount":round(avg_hc,2),
 "terminations_during_2025":len(exits),
 "annual_attrition_rate_pct":round(annual_attrition,2),
 "average_satisfaction_score":round(df.satisfaction_score.mean(),2),
 "average_annual_salary_eur":round(df.annual_salary_eur.mean(),2)
}])
kpis.to_csv(OUT/"kpi_summary.csv",index=False)

dept=df.groupby("department",as_index=False).agg(employee_records=("employee_id","count"),avg_salary_eur=("annual_salary_eur","mean"),avg_satisfaction=("satisfaction_score","mean"))
dept_exits=exits.groupby("department").size().rename("exits_2025")
dept=dept.merge(dept_exits,on="department",how="left").fillna({"exits_2025":0})
dept["exits_2025"]=dept.exits_2025.astype(int)
dept.to_csv(OUT/"department_summary.csv",index=False)

level=df.groupby("job_level",as_index=False).agg(employee_count=("employee_id","count"),avg_salary_eur=("annual_salary_eur","mean"),median_salary_eur=("annual_salary_eur","median"))
level.to_csv(OUT/"salary_by_level.csv",index=False)

# Export aggregate overtime/satisfaction view; no individual-level recommendations.
grouped=df.assign(exit_2025=df.termination_date.between(PERIOD_START,AS_OF)).groupby(["department","overtime"],as_index=False).agg(employee_count=("employee_id","count"),exits_2025=("exit_2025","sum"),avg_satisfaction=("satisfaction_score","mean"))
grouped.to_csv(OUT/"overtime_department_summary.csv",index=False)

plt.figure(figsize=(10,5)); plt.plot(headcount.month_end,headcount.headcount,marker="o")
plt.title("Month-end Headcount | 2025"); plt.xlabel("Month"); plt.ylabel("Employees"); plt.xticks(rotation=45); plt.tight_layout()
plt.savefig(CHARTS/"monthly_headcount.png",dpi=160); plt.close()
d=dept.sort_values("avg_satisfaction")
plt.figure(figsize=(9,5)); plt.barh(d["department"],d["avg_satisfaction"])
plt.title("Average Satisfaction by Department"); plt.xlabel("Average score (1-5)"); plt.tight_layout()
plt.savefig(CHARTS/"satisfaction_by_department.png",dpi=160); plt.close()
print("HR workforce analysis completed. Outputs:",OUT)
print(kpis.to_string(index=False))
