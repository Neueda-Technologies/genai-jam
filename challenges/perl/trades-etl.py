import csv
from pathlib import Path

# 1 setup: define mysql table name, engine type, and charset
TABLE_NAME = "nasdaq_prices"
DATABASE_ENGINE = "InnoDB"
DEFAULT_CHARSET = "latin1"
INPUT_FILE = "prices.csv"
SCHEMA_FILE = "mysqlCreateSchema.sql"
VALUES_FILE = "mysqlInsertValues.sql"


def infer_column_type(value):
    """Determine SQL data type based on value content."""
    if not value or value.strip() == "":
        return "varchar", 1
    
    value = value.strip()
    
    # Check if it contains letters -> varchar
    if any(c.isalpha() for c in value):
        return "varchar", len(value)
    
    # Check if it's a decimal number
    if '.' in value:
        parts = value.split('.')
        if len(parts) == 2:
            return "decimal", len(value)
    
    # Check if it's an integer
    if value.replace('.', '', 1).replace('-', '', 1).isdigit() or value.lstrip('-').isdigit():
        return "int", len(value)
    
    # Default to varchar
    return "varchar", len(value)


def get_max_length(column_values, column_index):
    """Get the maximum length needed for a column."""
    max_len = 1
    for row in column_values:
        if column_index < len(row):
            max_len = max(max_len, len(row[column_index].strip()))
    return max_len


# Begin CSV processing
# Specify input CSV file (prices.csv)
with open(INPUT_FILE, 'r') as f:
    reader = csv.reader(f)
    rows = list(reader)

# Extract headers and data
headers = rows[0]
data_rows = rows[1:]

# Infer column types from data
column_types = []
column_lengths = []

for col_idx in range(len(headers)):
    col_data = [row[col_idx] for row in data_rows if col_idx < len(row)]
    
    # Detect dominant type
    types_found = {}
    for value in col_data:
        dtype, length = infer_column_type(value)
        types_found[dtype] = types_found.get(dtype, 0) + 1
    
    # Use most common type
    dominant_type = max(types_found, key=types_found.get) if types_found else "varchar"
    max_length = get_max_length(data_rows, col_idx)
    
    column_types.append(dominant_type)
    column_lengths.append(max_length)

# Write CREATE TABLE schema to SQL file
with open(SCHEMA_FILE, 'w') as schema_file:
    schema_file.write(f"\nCREATE TABLE `{TABLE_NAME}` (\n")
    
    for idx, header in enumerate(headers):
        col_type = column_types[idx]
        col_len = column_lengths[idx]
        
        if col_type == "decimal":
            schema_file.write(f"`{header}` decimal({col_len},2)")
        else:
            schema_file.write(f"`{header}` {col_type}({col_len})")
        
        if idx < len(headers) - 1:
            schema_file.write(",\n")
        else:
            schema_file.write("\n")
    
    schema_file.write(f") ENGINE={DATABASE_ENGINE} DEFAULT CHARSET={DEFAULT_CHARSET};\n")

# Open a SQL file to write INSERT statements
with open(VALUES_FILE, 'w') as values_file:
    # Start a loop to read from CSV
    for row in data_rows:
        # Each row will correspond to an insert statement
        # Split CSV row by comma to get the fields for inserting
        values_str = ", ".join([f"'{val}'" for val in row])
        
        # Write the insert statement to the SQL file
        columns_str = ", ".join(headers)
        insert_statement = f"INSERT INTO {TABLE_NAME} ({columns_str}) VALUES ({values_str});\n"
        values_file.write(insert_statement)

print(f"✓ Processed {len(headers)} columns and {len(data_rows)} rows")
print(f"✓ Generated {SCHEMA_FILE}")
print(f"✓ Generated {VALUES_FILE}")
