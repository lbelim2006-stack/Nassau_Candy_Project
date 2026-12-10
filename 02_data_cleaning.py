
import pandas as pd

# Load dataset
df = pd.read_csv("data/raw/Nassau Candy Distributor.csv")

# Check dataset shape
print("Original Dataset Shape:")
print(df.shape)

# Check column data types
print("\nDATA TYPES:")
print(df.dtypes)

# Check original raw date values
print("\n===== RAW DATE VALUES =====")
print(df[["Order Date", "Ship Date"]].head(10).to_string(index=False))


# Convert date columns into datetime format

df["Order Date"] = pd.to_datetime(
    df["Order Date"], format="%d-%m-%Y"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"], format="%d-%m-%Y"
)

# Check updated data types
print("\nUPDATED DATA TYPES:")
print(df[["Order Date", "Ship Date"]].dtypes)

# Display date samples
print("\nDATE SAMPLES:")
print(df[["Order Date", "Ship Date"]].head())


# CHECK ORIGINAL DATE RANGE

print("\n===== ORIGINAL DATE CHECK =====")

print("\nOrder Date Range:")
print(df["Order Date"].min(), "to", df["Order Date"].max())

print("\nShip Date Range:")
print(df["Ship Date"].min(), "to", df["Ship Date"].max())

print("\nFirst 10 Original Date Records:")
print(df[["Order Date", "Ship Date"]].head(10).to_string(index=False))



# Check missing values
print("\nMISSING VALUES AFTER CLEANING:")
print(df.isnull().sum())

# Check duplicate records
print("\nDUPLICATE RECORDS:")
print(df.duplicated().sum())

# Check final dataset information
print("\nFINAL DATASET INFORMATION:")
print(df.info())

# DATA VALIDATION

print("\nNEGATIVE SALES:")
print((df["Sales"] < 0).sum())

print("\nZERO OR NEGATIVE UNITS:")
print((df["Units"] <= 0).sum())

print("\nNEGATIVE GROSS PROFIT:")
print((df["Gross Profit"] < 0).sum())

print("\nNEGATIVE COST:")
print((df["Cost"] < 0).sum())

print("\nSHIP DATE BEFORE ORDER DATE:")
print((df["Ship Date"] < df["Order Date"]).sum())


# CHECK UNUSUAL SHIPPING DURATION

df["Shipping Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

print("\nUNUSUAL SHIPPING DURATION:")
print("Average Shipping Days:", df["Shipping Days"].mean())
print("Records with shipping over 30 days:",
      (df["Shipping Days"] > 30).sum())

# Check updated dataset

print("\nUPDATED DATASET SHAPE:")
print(df.shape)

print("\nUPDATED COLUMNS:")
print(df.columns.tolist())

# Save cleaned dataset

df.to_csv(
    "data/processed/Nassau_Candy_Cleaned.csv",
    index=False
)

print("\nCleaned dataset saved successfully!")
