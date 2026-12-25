import pandas as pd
from pathlib import Path


def analyze_developer_data(input_file, output_file):
    # Load cleaned dataset
    df = pd.read_csv(input_file)

    # Check required columns
    required_columns = [
        "Work_Duration",
        "Break_Duration",
        "Task_Count",
        "Focus_Session",
        "Distraction_Count",
        "Workload_Level",
        "Productivity_Score"
    ]

    missing_columns = [
        col for col in required_columns if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    # Overall productivity analysis
    results = {
        "Metric": [
            "Average Work Duration",
            "Average Break Duration",
            "Average Task Count",
            "Average Focus Sessions",
            "Average Distractions",
            "Average Productivity Score"
        ],
        "Value": [
            df["Work_Duration"].mean(),
            df["Break_Duration"].mean(),
            df["Task_Count"].mean(),
            df["Focus_Session"].mean(),
            df["Distraction_Count"].mean(),
            df["Productivity_Score"].mean()
        ]
    }

    summary = pd.DataFrame(results)

    # Workload-wise productivity
    workload_analysis = (
        df.groupby("Workload_Level")["Productivity_Score"]
        .mean()
        .reset_index()
    )

    workload_analysis.columns = [
        "Workload_Level",
        "Average_Productivity"
    ]

    # Correlation analysis
    correlation = df[
        ["Distraction_Count", "Productivity_Score"]
    ].corr().iloc[0, 1]

    correlation_result = pd.DataFrame({
        "Metric": ["Distraction-Productivity Correlation"],
        "Value": [correlation]
    })

    # Combine analysis results
    final_results = pd.concat(
        [
            summary,
            workload_analysis.rename(
                columns={
                    "Workload_Level": "Metric",
                    "Average_Productivity": "Value"
                }
            ),
            correlation_result
        ],
        ignore_index=True
    )

    # Create output directory
    Path(output_file).parent.mkdir(
        parents=True, exist_ok=True
    )

    # Save results
    final_results.to_csv(output_file, index=False)

    print("Data analysis completed successfully.")
    print("\nOverall Summary:")
    print(summary)

    print("\nWorkload-wise Productivity:")
    print(workload_analysis)

    print("\nCorrelation:", correlation)
    print("\nResults saved to:", output_file)

    return final_results


if __name__ == "__main__":
    input_path = "data/processed/developer_activity_cleaned.csv"
    output_path = "reports/developer_analysis_results.csv"

    analyze_developer_data(input_path, output_path)
