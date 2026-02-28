import pandas as pd

# STEP 1: Read files
raw_df = pd.read_csv("raw_data.csv")
reference_df = pd.read_excel("reference_data.xlsx")

# STEP 2: Set the column to match
lookup_column = "lookup_key"   # ⚠ CHANGE THIS

# STEP 3: Remove duplicates from raw data
unique_values = raw_df[lookup_column].drop_duplicates()

# STEP 4: Filter reference data
mapped_df = reference_df[
    reference_df[lookup_column].isin(unique_values)
]

# STEP 5: Save output
mapped_df.to_csv("mapped_output.csv", index=False)

print("✅ Mapping completed successfully!")