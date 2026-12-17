import numpy as np
import pandas as pd


# Simulate 1000 motor insurance policies across kenyan towns
np.random.seed(42)
n = 1000

policies = pd.DataFrame({
      "Policy_ID":[f"POL-{1000 + i}" for i in range(n)],
      "City": np.random.choice(["Nairobi", "Mombasa", "Kisumu", "Nakuru"], n),
      "Cover_Type":np.random.choice(["Comprehensive", "Third-Party"], n, p=[0.4,0.6]),
      "Annual_Premium_KES":np.random.choice([12000, 18000, 45000, 75000], n),
      "Claims_Filed": np.random.poisson(lam=0.25, size=n),
      "Total_Claim_KES": np.round(np.random.lognormal(mean = 10.2, sigma=0.7, size=n), 2)
})


# Set claim payout to 0 where no claims were filed
policies.loc[policies["Claims_Filed"]== 0, "Total_Claim-KES"] = 0


#1. Group by City: calculate policy count, tottal premiums, total claims, and Loss Ratio
city_summary = policies.groupby("City").agg(
     Policy_Count=("Policy_ID", "count"),
     Total_Premium_KES=("Annual_Premium_KES", "sum"),
     Total_Claims_KES=("Total_Claim_KES","sum"),
     Claim_Frequency=("Claims_Filed","mean")
)

city_summary["Loss_Ratio_%"]=((
   city_summary["Total_Claims_KES"] / city_summary["Total_Premium_KES"]) * 100).round(2)
city_summary["Claim_Frequency"] = city_summary["Claim_Frequency"].round(4)


# Sort by highest Loss Ratio first
city_summary = city_summary.sort_values(by= "Loss_Ratio_%", ascending=False)

print("--- Portfolio Loss Ratio by City ---")
print(city_summary)


# 2. Multi-column groupby (City + Cover_Type) for granular pricing
cover_summary = policies.groupby(["City", "Cover_Type"]).agg(
    Policies=("Policy_ID", "count"),
    Avg_Claim_KES=("Total_Claim_KES", "mean")
).round(2)

print("\n--- Average Claim Cost by City & Cover Type ---")
print(cover_summary)