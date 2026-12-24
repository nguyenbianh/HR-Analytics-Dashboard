# DAX reference

## Measures (`_Measures` table)

| Measure | Formula | Meaning |
|---|---|---|
| Total Employees | `DISTINCTCOUNT(FactEmployee[EmployeeID])` | Everyone in the dataset, current and former |
| Total Payroll | `SUM(FactEmployee[Salary])` | Sum of annual salaries, current and former |
| Avg Age | `AVERAGE(FactEmployee[Age])` | Average age as of today |
| Avg Tenure | `AVERAGE(FactEmployee[TenureYears])` | Average years from hire date to today |
| Avg Satisfaction Score | `AVERAGE(FactEmployee[SatisfactionScore])` | Scale 1–5 |
| Avg Engagement Score | `AVERAGE(FactEmployee[EngagementScore])` | Scale 1–5 |
| Avg Absence Rate | `AVERAGE(FactEmployee[AbsenceRate])` | Average of each employee's absence rate |

**Turnover Rate**: employees who have left ÷ all employees on record.

```dax
Turnover Rate =
VAR _TotalEmployees = DISTINCTCOUNT(FactEmployee[EmployeeID])
VAR _TerminatedEmployees =
    COUNTROWS(FILTER(FactEmployee, NOT(ISBLANK(FactEmployee[TerminationDate]))))
RETURN
    COALESCE(DIVIDE(_TerminatedEmployees, _TotalEmployees), 0)
```

## Calculated columns (`FactEmployee`)

```dax
Age = DATEDIFF(FactEmployee[BirthDate], TODAY(), YEAR)

TenureYears = DATEDIFF(FactEmployee[HireDate], TODAY(), YEAR)

AgeCategory =
SWITCH(
    TRUE(),
    FactEmployee[Age] < 25, "Under 25",
    FactEmployee[Age] >= 25 && FactEmployee[Age] <= 34, "25-34",
    FactEmployee[Age] >= 35 && FactEmployee[Age] <= 44, "35-44",
    FactEmployee[Age] >= 45 && FactEmployee[Age] <= 54, "45-54",
    FactEmployee[Age] >= 55 && FactEmployee[Age] <= 64, "55-64",
    "65+"
)

-- 260 = working days per year
AbsenceRate = DIVIDE(FactEmployee[Absences], FactEmployee[TenureYears] * 260)

CostPerAbsence = (FactEmployee[Salary] / 260) * FactEmployee[Absences]

RetentionRisk =
VAR _retention_score = (FactEmployee[EngagementScore] + FactEmployee[SatisfactionScore]) / 2
RETURN
    SWITCH(
        TRUE(),
        _retention_score < 3, "High",
        _retention_score < 4, "Medium",
        "Low"
    )

Position = RELATED(DimPosition[Position])

Performance Score = RELATED(DimPerformance[PerformanceScore])
```

## Field parameter (`Employee Dimension`)

Drives the button row above the Workforce Metrics table, so one table can be sliced by five dimensions.

```dax
Employee Dimension = {
    ("Department", NAMEOF('DimDepartment'[Department]), 0),
    ("Position", NAMEOF('DimPosition'[Position]), 1),
    ("Manager Name", NAMEOF('DimManager'[ManagerName]), 7),
    ("Recruitment Source", NAMEOF('FactEmployee'[RecruitmentSource]), 8),
    ("Performance Score", NAMEOF('DimPerformance'[PerformanceScore]), 9)
}
```
