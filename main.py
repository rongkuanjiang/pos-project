from datetime import datetime
import pymysql
import pandas as pd
import requests
import json
import configparser

import logging
import os
import time

# Set up logging
logging.basicConfig(filename='service.log', level=logging.INFO)


# Writing to the config file
config = configparser.ConfigParser()

# Reading from the config file
# Get the full path of the config.ini file in the same folder as the script
config_file_path = os.path.join(os.path.dirname(__file__), 'config.ini')

# Reading from the config file
config.read(config_file_path)

db_host = config.get('DATABASE', 'Host')
db_port = int(config.get('DATABASE', 'Port'))
db_user = config.get('DATABASE', 'User')
db_password = config.get('DATABASE', 'Password')

api_url = config.get('API', 'URL')
api_key = config.get('API', 'Key')


def post_data_to_endpoint(url, headers, data_object):
    # Send the POST request
    response = requests.post(url, headers=headers, json=data_object)

    # Check the response status code
    if response.status_code == 200:
        print("Data successfully posted to the HTTP endpoint.")
    else:
        print("Failed to post data to the HTTP endpoint.")


def extract_data_and_post_to_endpoint():
    logging.info("connecting to database")
    # Establish a connection to the MySQL server
    connection = pymysql.connect(
        host=db_host, port=db_port, user=db_user, password=db_password, db="ospos"
    )

    # Load the configuration file
    # Load the configuration file
    with open(os.path.join(os.path.dirname(__file__), 'store_config.json'), "r") as config_file:
        config_data = json.load(config_file)

    # Extract the last_query_time from the configuration
    last_query_time = config_data.get("last_query_time", "")
    logging.info("last_query_time:", last_query_time)

    # Extract the _n from the configuration
    store_number = config_data.get("_n", 12)  # Default to 12 if not found

    new_query_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # Update the last_query_time in the configuration file
    config_data["last_query_time"] = new_query_time

    try:
        # Create a cursor object
        with connection.cursor() as cursor:
            # Execute the SQL query
            cursor.execute(
                """
    SELECT sl.sale_time, s.sale_id, LINE, S.item_id, i.name, s.quantity_purchased quantity, s.item_unit_price unit_price,  s.quantity_purchased * s.item_unit_price total_amount, coalesce(tax_amount, 0) tax
    FROM ospos_sales sl JOIN ospos_sales_items s ON sl.sale_id = s.sale_id JOIN ospos_items i ON s.item_id = i.item_id
    LEFT JOIN 
    (select sale_id, item_id, sum(item_tax_amount) tax_amount from ospos_sales_items_taxes GROUP BY sale_id, item_id) t
    ON s.item_id = t.item_id AND s.sale_id = t.sale_id
    WHERE sale_time >= %s
    """,
                (last_query_time,),
            )

            # Fetch all the rows
            data = cursor.fetchall()
    finally:
        # Close the database connection
        connection.close()

    # Convert the data into a pandas DataFrame
    df = pd.DataFrame(data)
    logging.info("number of records:", len(df.index))

    # Set the headers
    headers = {"x-api-key": api_key}

    for index, row in df.iterrows():
        data_object = {
            "data": {
                "sale_time": row[0].isoformat(),
                "sale_id": int(row[1]),
                "line": int(row[2]),
                "item_id": int(row[3]),
                "name": row[4],
                "amount": float(row[5]),
                "tax_amount": float(row[6]),
                "store_number": store_number,
            }
        }
        post_data_to_endpoint(api_url, headers, data_object)

    # Write the updated configuration data back to the file
    with open(os.path.join(os.path.dirname(__file__), 'store_config.json'), "w") as config_file:
        json.dump(config_data, config_file)


def job():
        extract_data_and_post_to_endpoint()