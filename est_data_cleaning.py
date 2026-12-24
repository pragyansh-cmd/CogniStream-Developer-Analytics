import unittest
import pandas as pd
import tempfile
from pathlib import Path

from data_cleaning import clean_developer_data


class TestDataCleaning(unittest.TestCase):

    def test_cleaning_process(self):
        with tempfile.TemporaryDirectory() as temp:
            input_file = Path(temp) / "input.csv"
            output_file = Path(temp) / "output.csv"

            data = {
                "Developer_ID": ["D01", "D02", "D02"],
                "Work_Date": [
                    "2026-12-20",
                    "2026-12-21",
                    "2026-12-21"
                ],
                "Work_Duration": [5, 6, 6],
                "Break_Duration": [1, 1, 1],
                "Task_Count": [4, 5, 5],
                "Focus_Session": [3, 4, 4],
                "Distraction_Count": [2, 1, 1],
                "Workload_Level": ["Medium", "High", "High"],
                "Productivity_Score": [80, 150, 150]
            }

            pd.DataFrame(data).to_csv(input_file, index=False)

            cleaned = clean_developer_data(
                str(input_file), str(output_file)
            )

            self.assertTrue(output_file.exists())
            self.assertEqual(len(cleaned), 2)
            self.assertTrue(
                cleaned["Productivity_Score"].between(0, 100).all()
            )


if _name_ == "_main_":
    unittest.main()
