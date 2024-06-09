import pandas as pd
import sqlalchemy

# MySQL connection details
db_username = 'fei'
db_password = 'kaka'
db_host = '192.168.1.110'
db_port = '3306'
db_name = 'ospos'

# Create the MySQL connection string
connection_string = f'mysql+pymysql://{db_username}:{db_password}@{db_host}:{db_port}/{db_name}'

# Create the SQLAlchemy engine
engine = sqlalchemy.create_engine(connection_string)

# Name of the MySQL table
table_name = 'ospos_items_taxes'

# Initialize an empty list to hold the data
data = []

# Loop through the range of item_ids
for item_id in range(4, 277):  # 277 is exclusive
    # Append a row for GST
    data.append([item_id, 'GST', 4.000])
    # Append a row for QST
    data.append([item_id, 'QST', 4.750])

# Create the DataFrame
df = pd.DataFrame(data, columns=['item_id', 'name', 'percent'])


# Insert the rows into the MySQL table
df.to_sql(table_name, engine, if_exists='append', index=False)

# Display the DataFrame
print(df)