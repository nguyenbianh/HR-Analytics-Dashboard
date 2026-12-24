"""Build data/hr-dataset.xlsx from the original Kaggle file (HRDataset_v14.csv).

The source dataset is licensed CC BY-NC-ND 4.0, so the standardized version is not
redistributed in this repository. This script recreates it locally.

Usage (from the repository root):
    pip install pandas openpyxl
    python scripts/prepare_dataset.py
"""

from pathlib import Path

import pandas as pd

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
SOURCE = DATA_DIR / "HRDataset_v14.csv"
TARGET = DATA_DIR / "hr-dataset.xlsx"

# Original column -> column used in the Power BI model
COLUMNS = {
    "EmpID": "EmployeeID",
    "Employee_Name": "EmployeeName",
    "Department": "Department",
    "Position": "Position",
    "ManagerName": "ManagerName",
    "PerformanceScore": "PerformanceScore",
    "MaritalDesc": "MaritalStatus",
    "Sex": "Gender",
    "DOB": "BirthDate",
    "CitizenDesc": "Citizenship",
    "RaceDesc": "Ethnicity",
    "DateofHire": "HireDate",
    "DateofTermination": "TerminationDate",
    "TermReason": "TerminationReason",
    "Termd": "IsTerminated",
    "Salary": "Salary",
    "EmploymentStatus": "EmploymentStatus",
    "EngagementSurvey": "EngagementScore",
    "EmpSatisfaction": "SatisfactionScore",
    "Absences": "Absences",
    "RecruitmentSource": "RecruitmentSource",
}

# The original IDs are incomplete or inconsistent, so each label gets one stable key.
DEPARTMENTS = [
    "Admin Offices", "Executive Office", "IT/IS",
    "Software Engineering", "Production", "Sales",
]
POSITIONS = [
    "Accountant I", "Administrative Assistant", "Area Sales Manager", "BI Developer",
    "BI Director", "CIO", "Data Architect", "Database Administrator", "Data Analyst",
    "Director of Operations", "Director of Sales", "IT Director", "IT Manager",
    "IT Support", "Network Engineer", "President & CEO", "Production Manager",
    "Production Technician I", "Production Technician II", "Sales Manager",
    "Senior BI Developer", "Software Engineer", "Software Engineering Manager",
    "Shared Services Manager", "Sr. Accountant", "Sr. DBA", "Sr. Network Engineer",
    "Principal Data Architect", "Enterprise Architect",
]
MANAGERS = [
    "Brandon LeBlanc", "Janet King", "Simon Roup", "Jennifer Zamora", "Eric Dougall",
    "Peter Monroe", "Board of Directors", "Alex Sweetwater", "Amy Dunn",
    "Brannon Miller", "Brian Champaigne", "David Stanley", "Debra Houlihan",
    "Elijiah Gray", "John Smith", "Kelley Spirea", "Ketsia Liebig", "Kissy Sullivan",
    "Lynn Daneault", "Michael Albert", "Webster Butler",
]
PERFORMANCE = ["PIP", "Needs Improvement", "Fully Meets", "Exceeds"]
MARITAL = ["Single", "Married", "Divorced", "Separated", "Widowed"]

FINAL_ORDER = [
    "EmployeeID", "EmployeeName", "DepartmentID", "Department", "PositionID", "Position",
    "ManagerID", "ManagerName", "PerformanceScoreID", "PerformanceScore",
    "MaritalStatusID", "MaritalStatus", "Gender", "BirthDate", "Citizenship", "Ethnicity",
    "HireDate", "TerminationDate", "TerminationReason", "IsTerminated", "Salary",
    "EmploymentStatus", "EngagementScore", "SatisfactionScore", "Absences",
    "RecruitmentSource",
]


def to_id(series: pd.Series, labels: list[str], start: int = 1) -> pd.Series:
    """Map labels to surrogate keys and fail loudly on an unknown label."""
    ids = series.map({label: i for i, label in enumerate(labels, start)})
    if ids.isna().any():
        raise ValueError(f"Unknown {series.name}: {sorted(series[ids.isna()].unique())}")
    return ids.astype(int)


def clean_name(name: str) -> str:
    """'Adinolfi, Wilson  K' -> 'Adinolfi, Wilson' (fix spacing, drop middle initial)."""
    last, first = (part.strip() for part in name.split(",", 1))
    words = first.split()
    if len(words) > 1 and len(words[-1]) == 1:
        words.pop()
    return f"{last}, {' '.join(words)}"


def main() -> None:
    if not SOURCE.exists():
        raise SystemExit(f"Missing {SOURCE}. See data/README.md for the download link.")

    raw = pd.read_csv(SOURCE)
    df = raw[list(COLUMNS)].rename(columns=COLUMNS)
    text_cols = [c for c in df if not pd.api.types.is_numeric_dtype(df[c])]
    df[text_cols] = df[text_cols].apply(lambda s: s.str.strip())

    # Labels
    df["EmployeeName"] = df["EmployeeName"].map(clean_name)
    df["Position"] = df["Position"].str.replace(r"^IT Manager - .*", "IT Manager", regex=True)
    df["ManagerName"] = df["ManagerName"].replace("Brandon R. LeBlanc", "Brandon LeBlanc")
    df["RecruitmentSource"] = df["RecruitmentSource"].replace(
        "On-line Web application", "Website"
    )
    df["TerminationReason"] = (
        df["TerminationReason"]
        .map(lambda s: s[0].upper() + s[1:])
        .replace(["Learned that he is a gangster", "Fatal attraction"], "Gross misconduct")
    )

    # Dates (birth years are stored with two digits: 83 means 1983)
    df["BirthDate"] = pd.to_datetime(df["BirthDate"], format="%m/%d/%y")
    future = df["BirthDate"] > pd.Timestamp("2010-01-01")
    df.loc[future, "BirthDate"] -= pd.DateOffset(years=100)
    for col in ("HireDate", "TerminationDate"):
        df[col] = pd.to_datetime(df[col], format="%m/%d/%Y")

    # Keys
    df["DepartmentID"] = to_id(df["Department"], DEPARTMENTS)
    df["PositionID"] = to_id(df["Position"], POSITIONS)
    df["ManagerID"] = to_id(df["ManagerName"], MANAGERS)
    df["PerformanceScoreID"] = to_id(df["PerformanceScore"], PERFORMANCE)
    df["MaritalStatusID"] = to_id(df["MaritalStatus"], MARITAL, start=0)

    df = df[FINAL_ORDER].sort_values("EmployeeID", ignore_index=True)
    with pd.ExcelWriter(TARGET, engine="openpyxl", datetime_format="yyyy-mm-dd") as writer:
        df.to_excel(writer, sheet_name="workforce", index=False)
    print(f"Wrote {len(df)} employees x {df.shape[1]} columns to {TARGET}")


if __name__ == "__main__":
    main()
