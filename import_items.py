import pandas as pd

# Set the pandas display options
pd.set_option('display.max_columns', None)

# Path to the CSV file
csv_file = 'C:/Users/Infer/Downloads/test.csv'

# Read the CSV file into a pandas DataFrame
df = pd.read_csv(csv_file, encoding='ISO-8859-1')

# Print out all the columns
print(df.columns)

# Create a dictionary of old column names and new column names
column_mapping = {'Item Number': 'item_number', 'Item Name': 'name',
                  'Item Description': 'description', 'Regular Price':'unit_price',
                  'Department Name': 'category', 'Qty 1':'receiving_quantity',
                  }

columns_to_keep = [v for k,v in column_mapping.items()]


# Rename columns in the DataFrame using the dictionary
df.rename(columns=column_mapping, inplace=True)



# Drop columns in the DataFrame that are not in the dictionary column_mapping
df = df[columns_to_keep]
# append columns
# df["supplier_id"] = ""

# Print out all the columns
print(df.columns)

