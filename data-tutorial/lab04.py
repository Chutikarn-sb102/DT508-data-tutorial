import pandas as pd
import numpy as np
df = pd. read_csv ("salary.csv")

# ตรวจสอบ Missing Values
print (df. isnull ().sum ())
print (df. isnull ().sum ()/len(df)*100)

# วิธีจัดการ Missing Values
df_clean = df.dropna()

#p = df["Salary"].fillna (df["Salary"].mean ())
#df["Job"].fillna (df["Job"].mode ())

#print(f"duplicates: {df.duplicated().sum()}")
#df = df.drop_duplicates ()

#print(df.describe())

print(df["Salary"].mean())
