
import kagglehub
from kagglehub import KaggleDatasetAdapter
from pathlib import Path

# Set the CSV filename
file_path = "healthcare_dataset.csv"

# Load the latest dataset
df = kagglehub.dataset_load(
    KaggleDatasetAdapter.PANDAS,
    "prasad22/healthcare-dataset",
    file_path,
)

# Create assets folder
assets_folder = Path("assets")
assets_folder.mkdir(exist_ok=True)

# Save the dataset
df.to_csv(assets_folder / "healthcare.csv", index=False)

print("Dataset downloaded successfully!")
print(df.head())
print(f"Total records: {len(df)}")
