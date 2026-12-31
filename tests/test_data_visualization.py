import unittest
import pandas as pd
import tempfile
from pathlib import Path

from src.data_visualization import create_visualizations


class TestDataVisualization(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()

        self.input_file = Path(self.temp_dir.name) / "input.csv"
        self.output_dir = Path(self.temp_dir.name) / "visualizations"

        sample_data = {
            "Workload_Level": [
                "Low", "Medium", "High", "Low", "High"
            ],
            "Distraction_Count": [1, 3, 5, 2, 4],
            "Productivity_Score": [90, 75, 50, 85, 60]
        }

        pd.DataFrame(sample_data).to_csv(
            self.input_file, index=False
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_visualization_files_are_created(self):
        create_visualizations(
            str(self.input_file),
            str(self.output_dir)
        )

        expected_files = [
            "productivity_distribution.png",
            "workload_productivity.png",
            "distraction_productivity.png"
        ]

        for filename in expected_files:
            file_path = self.output_dir / filename

            self.assertTrue(
                file_path.exists(),
                f"{filename} was not created"
            )

            self.assertGreater(file_path.stat().st_size, 0)

    def test_output_directory_is_created(self):
        create_visualizations(
            str(self.input_file),
            str(self.output_dir)
        )

        self.assertTrue(self.output_dir.exists())


if __name__ == "__main__":
    unittest.main()
