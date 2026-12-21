import pandas as pd
from pathlib import Path

def validate_dataset(data):

    print("DATA VALIDATION REPORT")
    print("----------------------")

    required_columns = [
        "Developer_ID",
        "Work_Date",
        "Work_Duration",
        "Break_Duration",
        "Task_Count",
        "Focus_Session",
        "Distraction_Count",
        "Workload_Level",
        "Productivity_Score"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in data.columns
    ]

    if missing_columns:
        print("Missing columns:", missing_columns)
        return

    print("All required columns are present.")

    print("\nMissing Values:")
    print(data.isnull().sum())

    print("\nDuplicate Rows:")
    print(data.duplicated().sum())

    numeric_columns = [
        "Work_Duration",
        "Break_Duration",
        "Task_Count",
        "Focus_Session",
        "Distraction_Count",
        "Productivity_Score"
    ]

    print("\nInvalid Numeric Values:")
    for col in numeric_columns:
        values = pd.to_numeric(data[col], errors="coerce")
        print(col, ":", values.isnull().sum())

    print("\nInvalid Productivity Scores:")
    scores = pd.to_numeric(
        data["Productivity_Score"], errors="coerce"
    )
    print(((scores < 0) | (scores > 100)).sum())

    print("\nInvalid Workload Levels:")
    valid_levels = ["Low", "Medium", "High"]
    print((~data["Workload_Level"].isin(valid_levels)).sum())

    print("\nValidation completed.")


if __name__ == "__main__":
    file_path = (
        Path(__file__).resolve().parents[1]
        / "data" / "raw" / "developer_activity_sample.csv"
    )

    dataset = pd.read_csv(file_path)
    validate_dataset(dataset)
