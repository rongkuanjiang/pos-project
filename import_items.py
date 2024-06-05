import pandas as pd

# Path to the CSV file
csv_file = '/path/to/your/csv/file.csv'

# Read the CSV file into a pandas DataFrame
df = pd.read_csv(csv_file)

# Print out all the columns
print(df.columns)


