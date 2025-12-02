import pandas as pd

input_file = "json\data.json"
output_file = "data.csv"

df = pd.read_json(input_file)
df.to_csv(output_file, index=False)

print("JSON converted to CSV successfully!")
