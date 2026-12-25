# HR Analytics Dashboard

An interactive Power BI report on 311 current and former employees that shows **who leaves, why, and where HR should act first**.

![Power BI](https://img.shields.io/badge/Power%20BI-Desktop-F2C811)
![DAX](https://img.shields.io/badge/DAX-10%20measures-0077B6)
![Power Query](https://img.shields.io/badge/Power%20Query-M-217346)
![Data model](https://img.shields.io/badge/Data%20model-Star%20schema-012A4A)

![Executive Summary page](screenshots/executive-summary.png)

## 🎯 Business problem

One in three employees on record has left the company (104 of 311). HR needs one place to answer:

- Which departments, managers and roles lose the most people?
- Why do people leave?
- Which hiring channels bring in people who stay?
- Is high satisfaction enough to keep people?

## 💡 Key insights and recommendations

Every insight can be reproduced in the report with the clicks shown in the third column.

| # | Insight | Where to see it | Recommendation |
|---|---|---|---|
| 1 | **Production has the highest turnover: 39.71%, against 33.44% company-wide.** It is also the largest department (209 of 311 employees on record). Production Technician II reaches 45.61%. | *Turnover Rate by Department* chart; metrics table → **Position** | Make Production the first retention priority, starting with Technician II. |
| 2 | **Pay and unhappiness are Production issues.** All 14 "Unhappy" and all 11 "More money" exits come from this department. | Slicer **Department = Production** → *Termination Reasons* chart | Review Production pay and working conditions, and hold stay interviews. |
| 3 | **The hiring channel matters.** Turnover is 61.22% for Google Search and 55.17% for Diversity Job Fair, but 16.13% for Employee Referral. | Metrics table → **Recruitment Source** | Expand the referral program and review screening for high-turnover channels. |
| 4 | **Turnover varies widely between Production managers**, from 23.81% (Ketsia Liebig) to 61.90% (Amy Dunn, Webster Butler), with 21 employees on record each. | Slicer **Department = Production** → metrics table → **Manager Name** | Learn what low-turnover teams do differently and coach the others. |
| 5 | **High satisfaction does not guarantee retention.** Software Engineering has the highest satisfaction (4.1) but the second-highest turnover (36.36%). It has only 11 people on record. | Metrics table → **Department** | Do not rely on satisfaction alone; add exit and stay interviews. |

> These insights show association, not cause. Small groups should be read with care.

## 📊 Dashboard pages

**Executive Summary** gives the overview: seven KPI cards, termination reasons, turnover by department, recruitment sources, and a metrics table that switches between five dimensions with one click: department, position, manager, recruitment source and performance score. The KPI cards and the age and gender charts describe current employees; turnover, termination reasons and recruitment sources cover everyone on record.

**Workforce Database** gives the detail behind the numbers: one row per employee, with conditional formatting on satisfaction and retention risk. Former employees are marked "Left" instead of getting a risk level.

![Workforce Database page](screenshots/workforce-database.png)

Both pages can be filtered by department, manager and performance score.

## 🧩 Data model

A star schema with one fact table (`FactEmployee`) and five dimensions (department, position, manager, performance, marital status), joined by one-to-many, single-direction relationships. Measures sit in their own table.

![Star schema data model](screenshots/data-model.png)

## 🛠️ Process

| Step | Work |
|---|---|
| **Clean** | Reduced 36 columns to 26, rebuilt inconsistent IDs, standardized names, job titles and termination reasons |
| **Transform** | Used Power Query to split the flat file into a fact table and five dimensions, with trimming, deduplication and data typing |
| **Model** | Built the star schema, 10 DAX measures and calculated columns for age, tenure, absence rate and retention risk |
| **Design** | Applied a custom theme and icon set, a field parameter for dimension switching, page navigation and conditional formatting |

Details: [data dictionary](docs/data-dictionary.md) · [DAX reference](docs/dax-measures.md)

## 📏 How to read the KPIs

- **Turnover Rate (33.44%)** is cumulative: everyone who left between 2010 and 2018 ÷ everyone on record. It is not an annual rate.
- **Active Employees (207)**, **Active Payroll ($14.63M)**, **Average Age**, **Average Tenure**, **Absence Rate** and **Satisfaction Score** on the KPI cards cover current employees only.
- **Total Employees (311)** in the metrics table also counts the 104 people who left, because it is the base of the Turnover Rate. Satisfaction Score in that table covers everyone on record as well.
- **Tenure** runs from the hire date to the termination date, or to today for current employees. The data records no exits after November 2018, so the report assumes the company is still operating and these employees still work there.
- **Absence Rate** is absences ÷ 260 working days. The source does not state the period covered by the absence count, so the report assumes one year.

## 🚀 Open the report

You need [Power BI Desktop](https://www.microsoft.com/power-platform/products/power-bi/desktop) (Windows) and Python 3.9 or later.

1. Clone or download this repository.
2. Create the Excel file by following [data/README.md](data/README.md).
3. Open `pbix/hr-analytics-dashboard.pbit`.
4. In `DataFolderPath`, enter the full path of your `data` folder, ending with a backslash, for example `C:\Projects\HR-Analytics-Dashboard\data\`, then select **Load**.

## 📁 Repository structure

```text
HR-Analytics-Dashboard/
├── README.md
├── assets/
│   ├── icons/                     # KPI card icons
│   └── theme/                     # Power BI theme (JSON)
├── data/
│   └── README.md                  # how to get the dataset
├── docs/
│   ├── data-dictionary.md
│   └── dax-measures.md
├── pbix/
│   └── hr-analytics-dashboard.pbit
├── screenshots/
└── scripts/
    └── prepare_dataset.py         # recreates the cleaned Excel file
```

## 📚 Data source and license

[Human Resources Data Set](https://www.kaggle.com/datasets/rhuebner/human-resources-data-set) by Dr. Carla Patalano and Dr. Rich Huebner, licensed [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/). It is a synthetic teaching dataset about a fictitious company, so no real employee appears in this project.

I standardized labels and IDs before the analysis, so the working file is not identical to the original. Salaries, dates, scores and absence counts are unchanged. [See the full list of changes](docs/data-dictionary.md#changes-from-the-original-dataset). The modified file is not shared here because the license does not allow it.

## 👤 Author

**Nguyen Bi Anh (Jason Nguyen)**, aspiring Data Analyst

📧 [nguyenbianh.work@gmail.com](mailto:nguyenbianh.work@gmail.com) · 💻 [github.com/nguyenbianh](https://github.com/nguyenbianh)
