"""
Data Cleaning Script

This script:
- loads raw bacteria dataset
- cleans text columns
- removes duplicates
- standardizes values
- saves cleaned dataset
"""

from pathlib import Path
import pandas as pd

# project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

RAW_FILE = DATA_DIR / "bacteria-list-raw.csv"
CLEAN_FILE = DATA_DIR / "bacteria-list-clean.csv"

print("Loading dataset...")
df = pd.read_csv(RAW_FILE)

print("\nDataset info")
df.info()

print("\nColumn names")
print(df.columns)

# -------------------------
# TEXT CLEANING
# -------------------------

print("\nCleaning text columns...")

df["Where Found"] = df["Where Found"].str.lower().str.strip()
df["Harmful to Humans"] = df["Harmful to Humans"].str.strip()

# -------------------------
# STANDARDIZE SPECIES NAMES
# -------------------------

print("\nStandardizing species names...")

df["Name"] = (
    df["Name"]
    .str.replace(r".*\((.*)\)", r"\1", regex=True)
    .str.strip()
)

# -------------------------
# REMOVE DUPLICATES
# -------------------------

before = len(df)

df = df.drop_duplicates(subset="Name")

after = len(df)

print(f"\nRemoved {before - after} duplicate rows")

# -------------------------
# CHECK VALUES
# -------------------------

print("\nUnique values in Harmful column:")
print(df["Harmful to Humans"].unique())

# -------------------------
# SAVE CLEAN DATA
# -------------------------

df.to_csv(CLEAN_FILE, index=False)

print("\nClean dataset saved to:")
print(CLEAN_FILE)