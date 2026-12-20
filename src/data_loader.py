import pandas as pd

def load_dataset(file_path):
    try:
        data = pd.read_csv(file_path)
        return data
    except FileNotFoundError:
        print("Dataset file not found.")
        return None

def inspect_dataset(data):
    if data is not None:
        print("\nDataset Preview:")
        print(data.head())

        print("\nDataset Information:")
        print(data.info())

        print("\nMissing Values:")
        print(data.isnull().sum())

        print("\nDataset Shape:")
        print(data.shape)


if __name__ == "__main__":
    dataset = load_dataset(
        "data/raw/developer_activity_sample.csv"
    )
    inspect_dataset(dataset)
