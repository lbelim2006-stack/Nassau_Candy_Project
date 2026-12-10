
import pandas as pd

# Load the dataset
file_path = "data/raw/Nassau Candy Distributor.csv"

df = pd.read_csv(file_path)

# Display first 5 rows
print("FIRST 5 ROWS")
print(df.head())

# Dataset information
print("\nDATASET INFORMATION")
print(df.info())

# Total rows and columns
print("\nDATASET SHAPE")
print(df.shape)

# Column names
print("\nCOLUMN NAMES")
print(df.columns.tolist())


# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

# Check date columns
print("\nDATE COLUMN SAMPLE")
print(df[["Order Date", "Ship Date"]].head())

# Check dataset statistics
print("\nNUMERICAL SUMMARY")
print(df.describe())



print("\nMISSING VALUES")
print(df.isnull().sum())

print("\nDUPLICATE RECORDS")
print(df.duplicated().sum())

print("\nDATE COLUMN SAMPLE")
print(df[["Order Date", "Ship Date"]].head())

print("\nNUMERICAL SUMMARY")
print(df.describe())

