import pandas as pd
from sqlalchemy import create_engine
import urllib.parse

# Extracting data from csv file
df = pd.read_csv("D:\ETL Practise\ETL_Practise\Mall_Customers_Enhanced.csv")

def IncomeCategory(income):
    if income <=20:
        return "Low"
    elif income <=40:
        return "Average"
    elif income <=60:
        return "High"
    else:
        return "Excellent"

def SpendingCategory(spend):
    if 0< spend <= 10:
        return "very Low"
    elif spend <=30:
        return "Low"
    elif spend <=50:
        return "Average"
    elif spend <=80:
        return "High"
    elif 80 < spend <= 100:
        return "Very High"
    else:
        return "Invalid"



def classify_age(age):
    if age <= 12:
        return "Child"
    elif age <= 19:
        return "Teen"
    elif age <= 35:
        return "Young Adult"
    elif age <= 59:
        return "Adult"
    else:
        return "Senior"


def classify_loyalty(years):
    if 0 < years < 1:
        return "New"
    elif years <= 2:
        return "Promising"
    elif years <= 5:
        return "loyal"
    elif years <=7:
        return "Established"
    elif years > 7:
        return "VIP"
    else:
        return "Invalid"

# print(df.head())
# print(df.info())
# print(df.describe())


# Here is the Transformation of CSV file

df = df.drop_duplicates()
df = df.dropna()

df["Income_Category"] = df['Annual Income (k$)'].apply(IncomeCategory)

df["Spending_Category"] = df["Spending Score (1-100)"].apply(SpendingCategory)

df["Saving"] = round((df["Estimated Savings (k$)"] / df["Annual Income (k$)"])*100,1)

df["Age_Category"] = df["Age"].apply(classify_age)

df["Loyalty"] = df["Loyalty Years"].apply(classify_loyalty)
df = df[~df["Loyalty"].isin(["Invalid"])]

# df = df.rename(columns={
#     "Annual Income (k$)" : "Income(Annual)",
#     "Estimated Savings (k$)" : "Saving(Annual)"
# })

df = df.drop(["Age","CustomerID","Gender","Age Group","Annual Income (k$)","Estimated Savings (k$)","Spending Score (1-100)","Loyalty Years"],axis=1)

# print(df)

# print(df.Age_Category.describe())

print(df["Income_Category"].value_counts())
print(df["Spending_Category"].value_counts())
print(df["Age_Category"].value_counts())
print(df["Loyalty"].value_counts())

print(df.groupby("Loyalty")["Saving"].mean().round(2))
print(df.groupby("Income_Category")["Credit Score"].mean().round(2))
print(df.groupby("Age_Category")["Saving"].mean().round(2))
print(df.groupby("Age_Category")["Spending_Category"].value_counts())



# Load as a Excel File
df.to_excel("Transform.xlsx",index=False, engine='xlsxwriter')


#loading in Data base

# Database credentials
username = "root"
raw_password = "@M.S._Magar7"    # Your real password
password = urllib.parse.quote_plus(raw_password)  # Encodes special characters
host = "localhost"
database = "mall_customers"

# Create connection string safely
engine = create_engine(f"mysql+pymysql://{username}:{password}@{host}/{database}")

# Table name (no spaces!)
table_name = "customer_data"

# Load DataFrame into MySQL
df.to_sql(name=table_name, con=engine, if_exists="replace", index=False)

print("Data loaded successfully!")