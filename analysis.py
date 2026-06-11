import pandas as pd

# Load data
df = pd.read_csv("sales_data.csv")

print("Dataset:")
print(df)

print("\nSummary Statistics:")
print(df.describe())

print("\nTotal Sales:", df["Sales"].sum())
print("Average Sales:", df["Sales"].mean())

best_month = df.loc[df["Sales"].idxmax(), "Month"]
print("Best Sales Month:", best_month)
