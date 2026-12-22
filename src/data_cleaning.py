import pandas as pd
from pathlib import Path

def clean_dataset(data):

    print("Starting data cleaning...")

    original_rows = len(data)

    # Remove duplicate records
    data = data.drop_duplicates()

    # Convert date column
    data["Work_Date"] = pd.to_datetime(
        data["Work_Date"], errors="coerce"
    )

    # Convert numeric columns
    numeric_columns = [
        "Work_Duration",
        "Break_Duration",
        "Task_Count",
        "Focus_Session",
        "Distraction_Count",
        "Productivity_Score"
    ]

    for col in numeric_columns:
        data[col] = pd.to_numeric(
            data[col], errors="coerce"
        )

    # Remove invalid productivity scores
    data.loc[
        (data["Productivity_Score"] < 0) |
        (data["Productivity_Score"] > 100),
        "Productivity_Score"
    ] = pd.NA

    # Fill missing numeric values with median
    for col in numeric_columns:
        median_value = data[col].median()
        if pd.notna(median_value):
            data[col] = data[col].fillna(median_value)

    # Remove rows with missing essential information
    data = data.dropna(
        subset=["Developer_ID", "Work_Date"]
    )

    print("Original rows:", original_rows)
    print("Cleaned rows:", len(data))
    print("Removed rows:", original_rows - len(data))

    return data


if __name__ == "__main__":

    root = Path(__file__).resolve().parents[1]

    input_file = root / "data/raw/developer_activity_sample.csv"
    output_file = root / "data/processed/developer_activity_cleaned.csv"

    dataset = pd.read_csv(input_file)
    cleaned_data = clean_dataset(dataset)

    output_file.parent.mkdir(parents=True, exist_ok=True)
    cleaned_data.to_csv(output_file, index=False)

    print("Cleaned dataset saved successfully!")
