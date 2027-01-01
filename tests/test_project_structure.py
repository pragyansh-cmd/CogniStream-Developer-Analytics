import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


class TestProjectStructure(unittest.TestCase):

    def test_main_files_exist(self):
        required_files = [
            "README.md",
            "requirements.txt",
            "app.py",
            "src/data_loader.py",
            "src/data_validation.py",
            "src/data_cleaning.py",
            "src/data_analysis.py",
            "src/data_visualization.py",
            "docs/project_requirements.md",
            "docs/dataset_plan.md",
            "docs/data_dictionary.md",
            "docs/data_cleaning_plan.md",
            "docs/dashboard_setup_guide.md"
        ]

        for file_name in required_files:
            with self.subTest(file=file_name):
                file_path = PROJECT_ROOT / file_name
                self.assertTrue(
                    file_path.is_file(),
                    f"Missing project file: {file_name}"
                )

    def test_required_directories_exist(self):
        required_directories = [
            "src",
            "tests",
            "docs",
            "data",
            "data/raw",
            "data/processed",
            "reports"
        ]

        for directory in required_directories:
            with self.subTest(directory=directory):
                directory_path = PROJECT_ROOT / directory
                self.assertTrue(
                    directory_path.is_dir(),
                    f"Missing directory: {directory}"
                )

    def test_sample_dataset_exists(self):
        dataset = (
            PROJECT_ROOT /
            "data/raw/developer_activity_sample.csv"
        )

        self.assertTrue(
            dataset.is_file(),
            "Sample dataset is missing"
        )


if __name__ == "__main__":
    unittest.main()
