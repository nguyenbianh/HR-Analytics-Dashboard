# Data dictionary

One row per employee (311 rows). Source: [Human Resources Data Set, version 14](https://www.kaggle.com/datasets/rhuebner/human-resources-data-set) by Dr. Carla Patalano and Dr. Rich Huebner. The company and its employees are fictitious.

## Source file: `hr-dataset.xlsx`, sheet `workforce`

| Column | Type | Description | Values / range |
|---|---|---|---|
| EmployeeID | Integer | Unique employee key | 10001–10311 |
| EmployeeName | Text | Last name, first name | 311 unique |
| DepartmentID / Department | Integer / Text | Department | 6 departments |
| PositionID / Position | Integer / Text | Job title | 29 positions |
| ManagerID / ManagerName | Integer / Text | Direct manager | 21 managers |
| PerformanceScoreID / PerformanceScore | Integer / Text | Latest performance rating | 1 PIP, 2 Needs Improvement, 3 Fully Meets, 4 Exceeds |
| MaritalStatusID / MaritalStatus | Integer / Text | Marital status | 0 Single, 1 Married, 2 Divorced, 3 Separated, 4 Widowed |
| Gender | Text | Gender | F, M (shown as Female, Male in the report) |
| BirthDate | Date | Date of birth | 1951-01-02 to 1992-08-17 |
| Citizenship | Text | Citizenship status | 3 categories |
| Ethnicity | Text | Ethnicity | 6 categories |
| HireDate | Date | Start date | 2006-01-09 to 2018-07-09 |
| TerminationDate | Date | Exit date, blank if still employed | 2010-08-30 to 2018-11-10 |
| TerminationReason | Text | Reason for leaving | 15 reasons, or `N/A-StillEmployed` |
| IsTerminated | Integer | 1 if the employee has left | 0 (207), 1 (104) |
| Salary | Integer | Annual salary, USD | 45,046–250,000 |
| EmploymentStatus | Text | Current status | Active, Voluntarily Terminated, Terminated for Cause |
| EngagementScore | Decimal | Engagement survey result | 1.12–5.00 |
| SatisfactionScore | Integer | Self-reported satisfaction | 1–5 |
| Absences | Integer | Number of absences; period not stated in the source, treated as one year | 1–20 |
| RecruitmentSource | Text | Hiring channel | 8 sources |

## Changes from the original dataset

| Change | Detail |
|---|---|
| Columns | 36 reduced to 26: unused fields removed, the rest renamed |
| IDs | Department, position, manager and performance IDs rebuilt so each label has exactly one key |
| Employee names | Spacing fixed, middle initials removed |
| Job titles | `IT Manager - DB`, `- Infra` and `- Support` merged into `IT Manager` |
| Termination reasons | Capitalization standardized; two one-off reasons merged into `Gross misconduct` |
| Other labels | `Brandon R. LeBlanc` → `Brandon LeBlanc`; `On-line Web application` → `Website` |

Salaries, dates, scores and absence counts are unchanged. Every step is in [`prepare_dataset.py`](../scripts/prepare_dataset.py).
