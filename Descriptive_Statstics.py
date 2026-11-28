import pandas as pd
import numpy as np

df= pd.read_csv("FMCG_Retail_Dataset.csv")
print("DataSet Loaded successfully")

print("Rows: ",df.shape[0])
print("Coulmns: ",df.shape[1])

print("Statstical summary of coulmns")
print("-" * 60)

print(df.describe())

print("\nSTATISTICAL SUMMARY INCLUDING CATEGORICAL COLUMNS")
print("=" * 60)

print(df.describe(include="all"))