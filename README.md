DATA MAPPING PROJECT
--------------------

1. Project Overview
-------------------
This project filters and maps data between two datasets.

The script reads:
- raw_data.csv (contains unique lookup values)
- reference_data.xlsx (contains master reference data)

It matches values from raw_data.csv with a specific column
in reference_data.xlsx and extracts the full matching rows.

The final output is saved as:
mapped_output.csv


2. What the Script Does
-----------------------
- Reads raw_data.csv
- Reads reference_data.xlsx
- Removes duplicate lookup values
- Filters only matching rows from reference data
- Exports the matched rows into mapped_output.csv
- Ensures no duplicate entries


3. Required Libraries
---------------------
The following Python libraries are required:

- pandas
- openpyxl

To install them, run:

pip install pandas openpyxl


4. How to Run the Script
------------------------

Step 1: Open terminal in the project folder.

Step 2: Run the command:

python mapping_script.py

Step 3: After successful execution,
the file "mapped_output.csv" will be created in the same folder.


5. Output
---------
The output file contains:
- Only matching records
- All columns from reference_data.xlsx
- No duplicate values