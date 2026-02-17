import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Student_Marks.csv")

print("First 5 rows:")
print(df.head())

print("\nBasic Info:")
print(df.describe())

print("\nColumns names in dataset:")
print(df.columns)

print("\nChecking missing values:")
print(df.isnull().sum())

df.hist(figsize=(8,6))
plt.show()
