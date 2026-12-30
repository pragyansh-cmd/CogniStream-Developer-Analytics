import unittest
import pandas as pd
import tempfile
from pathlib import Path

from src.data_analysis import analyze_developer_data


class TestDataAnalysis(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        self.input_file = Path(self.temp_dir.name) / "input.csv"
        self.output_file = Path(self.temp_dir.name) / "results.csv"

        sample_data = {
            "Work_Duration": [5, 6, 4],
            "Break_Duration": [1, 1, 2],
            "Task_Count": [4, 5, 3],
            "Focus_Session": [3, 4, 2],
            "Distraction_Count": [2, 1, 4],
            "Workload_Level": ["Medium", "High", "Low"],
            "Productivity_Score": [80, 90, 60]
        }

        pd.DataFrame(sample_data).to_csv(
            self.input_file, index=False
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_analysis_creates_output_file(self):
        analyze_developer_data(
            str(self.input_file),
            str(self.output_file)
        )

        self.assertTrue(self.output_file.exists())

    def test_average_productivity(self):
        result = analyze_developer_data(
            str(self.input_file),
            str(self.output_file)
        )

        average_row = result[
            result["Metric"] == "Average Productivity Score"
        ]

        self.assertAlmostEqual(
            float(average_row.iloc[0]["Value"]),
            76.67,
            places=2
        )

    def test_workload_analysis(self):
        result = analyze_developer_data(
            str(self.input_file),
            str(self.output_file)
        )

        self.assertIn("High", result["Metric"].values)
        self.assertIn("Medium", result["Metric"].values)
        self.assertIn("Low", result["Metric"].values)


if __name__ == "__main__":
    unittest.main()
