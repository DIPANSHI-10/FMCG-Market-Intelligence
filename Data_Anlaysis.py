import pandas as pd
import numpy as np

df= pd.read_csv("FMCG_Retail_Dataset.csv")
print("DataSet Loaded successfully")

print("Rows: ",df.shape[0])
print("Coulmns: ",df.shape[1])

df.head()
#df.info()

# Missing value Analysis
# Misiing Values Count
missing_count = df.isnull().sum()

#print(missing_count)
# missing% calculate  
missing_percent = (missing_count/len(df)) * 100

missing_summary =  pd.DataFrame({
    "Missing Count": missing_count,
    "Missing Percentage": missing_percent
})

missing_summary = missing_summary[missing_summary["Missing Count"]>0]
print(missing_summary)


#Duplicate Data Analysis
total_dupliactes = df.duplicated().sum()   #Count Duplicate Values
unique_record = df.drop_duplicates().shape[0]

print("Total Duplicate Rows: ", total_dupliactes)
print("Total Unique Rows: ", unique_record)
print("Total Original Records: ", len(df))

duplicate_invoice = df["Invoice_ID"].duplicated().sum()
print("Duplicate Invoice IDs: ",duplicate_invoice)

#Datatype Analysis
print("\nDatatype of all columns")
print("-" * 50)

print(df.dtypes)

print("\nNUMBER OF COLUMNS IN EACH DATA TYPE")
print("-" * 50)

print(df.dtypes.value_counts())

# cretaing clean copy of dataset
clean = df.copy()
text_columns = clean.select_dtypes(include=["object","str"]).columns
for col in text_columns:
    clean[col] = clean[col].str.strip()

#Invoice date in date_time 
clean["Invoice_Date"]= pd.to_datetime(
    clean["Invoice_Date"], 
    format="%Y-%m-%d %H:%M:%S",
    errors="coerce"
)

#Convert numerical columns into numeric format
numeric_columns = [
    "Invoice_ID",
    "Units",
    "Stock_On_Hand",
    "Reorder_Level",
    "Lead_Time_Days",
    "Cost_Price",
    "Selling_Price",
    "Revenue",
    "Cost",
    "Margin",
    "Margin_%",
    "Customer_Age",
    "Loyalty_Flag"
]
for col in numeric_columns:
    clean[col] = pd.to_numeric(
        clean[col],
        errors="coerce"
    )
print("\nData Cleaned Succesfully")
print("-" *50)

clean.info()
print("\nFirst 5 cleaned records:")
print(clean.head())

print("Invalid Values: ")
print(clean["Invoice_Date"].isna().sum())

print("Missing values after type conversion:")
print(clean.isnull().sum().to_string())

print("-"*100)
print("Customer Age Anlysis")
print("-"*50)
print("\nAge Statistics (Available Values):")
print(clean["Customer_Age"].describe())

print("\nAge Distribution:")
print(clean["Customer_Age"].value_counts().sort_index())

print("Customer Gender Analysis")
print("-"*50)
print("\nGender Distribution (Including Missing):")
print(clean["Customer_Gender"].value_counts(dropna=False))

print("Missing Data Pattern")
print("-"*50)
print("Age Missing:" ,clean["Customer_Age"].isna().sum())
print("Gender Missing: ", clean["Customer_Gender"].isna().sum())

print("\nBoth Age and Gender Missing:")
print(
    (clean["Customer_Age"].isna() &
     clean["Customer_Gender"].isna()).sum()
)

print("\nAge Missing Percentage:",
      round(clean["Customer_Age"].isna().mean() * 100, 2), "%")

print("Gender Missing Percentage:",
      round(clean["Customer_Gender"].isna().mean() * 100, 2), "%")

# CUSTOMER AGE GROUP SEGMENTATION
print("-"*50)
print("\nCustomer Age Group Segmentation")

clean["Age_Group"] = pd.cut(
    clean["Customer_Age"],
    bins=[17,25,35,45,55,64],
    labels=[
        "18-25",
        "26-35",
        "36-45",
        "46-55",
        "56-64"
    ]
)

print("\nAge Group Distribution:")
print(clean["Age_Group"].value_counts().sort_index())

print("\nAge Group Percentage:")
print(
    (clean["Age_Group"].value_counts(normalize=True).sort_index() * 100)
    .round(2)
)

# Age Group VS Product Category Analysis
print("-"*50)
print("\nAGE GROUP VS CATEGORY")

age_category = pd.crosstab(
    clean["Age_Group"],
    clean["Category"]
)

print("\nTransaction Count:")
print(age_category)

print("\nCategory Percentage Within Each Age Group:")

age_category_percentage = pd.crosstab(
    clean["Age_Group"],
    clean["Category"],
    normalize="index"
) * 100
print(age_category_percentage.round(2))

# SAVE CLEANED DATASET

clean.to_csv("FMCG_Cleaned.csv", index=False)

print("\nCleaned dataset saved successfully!")
print("Final Dataset Shape:", clean.shape)