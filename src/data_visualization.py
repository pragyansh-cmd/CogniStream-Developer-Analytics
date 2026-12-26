import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


def create_visualizations(input_file, output_dir):
    # Load cleaned dataset
    df = pd.read_csv(input_file)

    # Check required columns
    required_columns = [
        "Workload_Level",
        "Distraction_Count",
        "Productivity_Score"
    ]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing column: {column}")

    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    # 1. Overall Productivity Distribution
    plt.figure(figsize=(8, 5))
    plt.hist(
        df["Productivity_Score"].dropna(),
        bins=10,
        edgecolor="black"
    )
    plt.title("Productivity Score Distribution")
    plt.xlabel("Productivity Score")
    plt.ylabel("Number of Records")
    plt.tight_layout()
    plt.savefig(output_path / "productivity_distribution.png")
    plt.close()

    # 2. Workload-wise Productivity
    workload_data = (
        df.groupby("Workload_Level")["Productivity_Score"]
        .mean()
    )

    plt.figure(figsize=(8, 5))
    workload_data.plot(kind="bar")
    plt.title("Average Productivity by Workload")
    plt.xlabel("Workload Level")
    plt.ylabel("Average Productivity Score")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig(output_path / "workload_productivity.png")
    plt.close()

    # 3. Distraction vs Productivity
    plt.figure(figsize=(8, 5))
    plt.scatter(
        df["Distraction_Count"],
        df["Productivity_Score"],
        alpha=0.7
    )
    plt.title("Distraction vs Productivity")
    plt.xlabel("Distraction Count")
    plt.ylabel("Productivity Score")
    plt.tight_layout()
    plt.savefig(output_path / "distraction_productivity.png")
    plt.close()

    print("All visualizations created successfully!")
    print("Saved in:", output_path)

    return [
        "productivity_distribution.png",
        "workload_productivity.png",
        "distraction_productivity.png"
    ]


if __name__ == "__main__":
    create_visualizations(
        "data/processed/developer_activity_cleaned.csv",
        "reports/visualizations"
    )
