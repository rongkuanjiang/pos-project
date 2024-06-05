from datetime import datetime
import pymysql
import pandas as pd
import requests
import json

# Establish a connection to the MySQL server
connection = pymysql.connect(host='localhost',
                             port=3306,
                             user='root',
                             password='',
                             db='ospos')

try:
    # Create a cursor object
    with connection.cursor() as cursor:
        # Execute the SQL query
        cursor.execute("""
SELECT s.sale_id, LINE, S.item_id, i.name, i.receiving_quantity * i.unit_price amount, tax_amount 
FROM ospos_sales_items s JOIN ospos_items i ON s.item_id = i.item_id
JOIN 
(select sale_id, item_id, sum(item_tax_amount) tax_amount from ospos_sales_items_taxes GROUP BY sale_id, item_id) t
ON s.item_id = t.item_id AND s.sale_id = t.sale_id
WHERE s.sale_id = 9 ORDER BY line asc
""")

        # Fetch all the rows
        data = cursor.fetchall()
finally:
    # Close the database connection
    connection.close()

# Convert the data into a pandas DataFrame
df = pd.DataFrame(data)

# Define the HTTP endpoint URL
url = "https://i0o2vpijue.execute-api.ca-central-1.amazonaws.com/prod/sales"

# Define the API key
api_key = "g0qMbyIIxSap8WpV1CuUC3yWGS3wiM2e26hOMCgP"

# Set the headers
headers = {
    "x-api-key": api_key
}

# Convert the DataFrame to JSON
json_data = df.to_json(orient="records")

first_row = df.iloc[0]

data_object = {
    "data": {
    "id": int(first_row[0]),
    "storeNumber": 12,
    "date": "2024-06-03",
    "amount": float(first_row[4])
    }
}

# Send the POST request
response = requests.post(url, headers=headers, json=data_object)

# Check the response status code
if response.status_code == 200:
    print("Data successfully posted to the HTTP endpoint.")
else:
    print("Failed to post data to the HTTP endpoint.")
print(df)