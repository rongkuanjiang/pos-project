import pandas as pd
import sqlalchemy

# Set the pandas display options
pd.set_option('display.max_columns', None)

# Path to the CSV file
csv_file = 'test.csv'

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
for col in df.columns:
    print(col)

# MySQL connection details
db_username = 'root'
db_password = ''
db_host = 'localhost'
db_port = '3306'
db_name = 'ospos'

# Create the MySQL connection string
connection_string = f'mysql+pymysql://{db_username}:{db_password}@{db_host}:{db_port}/{db_name}'

# Create the SQLAlchemy engine
engine = sqlalchemy.create_engine(connection_string)

# Name of the MySQL table
table_name = 'ospos_items'

# Insert the rows into the MySQL table
df.to_sql(table_name, engine, if_exists='append', index=False)
