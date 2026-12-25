# DAX reference

## Measures (`_Measures` table)

| Measure | Formula | Meaning |
|---|---|---|
| Active Employees | `CALCULATE([Total Employees], KEEPFILTERS(ISBLANK(FactEmployee[TerminationDate])))` | Current employees only |
| Active Payroll | `CALCULATE([Total Payroll], KEEPFILTERS(ISBLANK(FactEmployee[TerminationDate])))` | Sum of annual salaries, current employees only |
| Total Employees | `DISTINCTCOUNT(FactEmployee[EmployeeID])` | Everyone in the dataset, current and former |
| Total Payroll | `SUM(FactEmployee[Salary])` | Sum of annual salaries, current and former |
| Avg Age | `CALCULATE(AVERAGE(FactEmployee[Age]), KEEPFILTERS(ISBLANK(FactEmployee[TerminationDate])))` | Average age today, current employees only |
| Avg Tenure | `CALCULATE(AVERAGE(FactEmployee[TenureYears]), KEEPFILTERS(ISBLANK(FactEmployee[TerminationDate])))` | Average years since hire, current employees only |
| Avg Satisfaction Score | `AVERAGE(FactEmployee[SatisfactionScore])` | Scale 1–5 |
| Avg Engagement Score | `AVERAGE(FactEmployee[EngagementScore])` | Scale 1–5 |
| Avg Absence Rate | `AVERAGE(FactEmployee[AbsenceRate])` | Average of each employee's absence rate |

The Satisfaction Score and Absence Rate cards also carry a visual filter, `IsTerminated = "No"`, so that all current-staff cards describe the same 207 people.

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
-- Completed years, not calendar years crossed
Age = INT(YEARFRAC(FactEmployee[BirthDate], TODAY()))

-- Stops at the termination date for employees who left
TenureYears =
VAR _End = COALESCE(FactEmployee[TerminationDate], TODAY())
RETURN DIVIDE(DATEDIFF(FactEmployee[HireDate], _End, DAY), 365.25)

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

-- 260 = working days per year; assumes Absences covers one year
AbsenceRate = DIVIDE(FactEmployee[Absences], 260)

-- Total salary cost of an employee's absences
AbsenceCost = (FactEmployee[Salary] / 260) * FactEmployee[Absences]

RetentionRisk =
VAR _Score = (FactEmployee[EngagementScore] + FactEmployee[SatisfactionScore]) / 2
RETURN
    SWITCH(
        TRUE(),
        NOT ISBLANK(FactEmployee[TerminationDate]), "Left",
        _Score < 3, "High",
        _Score < 4, "Medium",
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
