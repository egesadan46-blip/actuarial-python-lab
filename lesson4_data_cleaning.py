import numpy as np
import pandas as pd

# Raw, messy insurance claims extract
raw_claims = pd.DataFrame({
    "Policy_ID":["POL-101", "POL-102", "POL-102", "POL-103", "POL-104", "POL-105"],
    "City":["nairobi", "MOMBASA", "MOMBASA", "Nairobi", "kisumu", "Nakuru"],
    "Driver_Age":[34, 45, 45, np.nan, 29, np.nan],
    "Claim_Amount_KES":[45000.0, 120000.0, 120000.0, np.nan, 32000.0, 85000.0],
    "Incident_Date":["2026-01-10", "2026-02-14", "2026-02-14", "15-03-2026", "2026-04-01", "2026-05-12"],
    "Reported_Date":["2026-01-12", "2026-02-20", "2026-02-20", "2026-03-25", "2026-04-02", "2026-06-01"],

 })

print("--- 1. Raw Messy Data ---")
print(raw_claims)


#2. Remove exact duplicate policy records
df= raw_claims.drop_duplicates(subset=["Policy_ID"]).copy()


#3. Clean inconsistent text (strip extra spaces and use title case)
df["City"] = df["City"].str.strip().str.title()


#4. Handle missing values (NaN)
df["Driver_Age"] = df["Driver_Age"].fillna(df["Driver_Age"].median())
df["Claim_Amount_KES"] = df["Claim_Amount_KES"].fillna(0)


#5. Parse mixed date formats and calculate Reporting Delay (in days)
df["Incident_Date"] = pd.to_datetime(df["Incident_Date"], format= "mixed")
df["Reported_Date"] = pd.to_datetime(df["Reported_Date"], format= "mixed")
df["Reporting_Delay_Days"] = (df["Reported_Date"] - df["Incident_Date"]).dt.days


print("\n--- 2. Cleaned Actuarial Dataset ---")
print(df)
print(f"\nAverage Claim Reporting Delay: {df['Reporting_Delay_Days'].mean():.1f} days")
                 