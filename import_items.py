import pandas as pd

# Path to the CSV file
csv_file = 'C:/Users/Infer/Downloads/test.csv'

# Read the CSV file into a pandas DataFrame
df = pd.read_csv(csv_file, encoding='ISO-8859-1')

# Print out all the columns
print(df.columns)


