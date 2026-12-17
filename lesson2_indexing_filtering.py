import pandas as pd


# Expanded mortality table across 6 age brackets
df = pd.DataFrame({
     "Age_Group": ["20-29", "30-39", "40-49", "50-59", "60-69", "70-79"],
     "Alive_lx":[100000, 99300, 97900, 95300, 90200, 81100],
     "Deaths_dx":[700, 1400, 2600, 5100, 9100, 14500]
})


# 1. Assigning new columns (Mortality rate qx & Survival rate px)
df["Mortality_qx"] = (df["Deaths_dx"] / df["Alive_lx"]).round(4)
df["Survival_px"] = (1 - df["Mortality_qx"]).round(4)

print("--- Full Life Table with qx and px ---")
print(df)


# 2. Position-based selection using iloc ( first 3 younger age brackets)
younger_cohorts = df.iloc[0:3]
print("\n--- Younger Cohorts (iloc[0:3]) ---")
print(younger_cohorts[["Age_Group", "Mortality_qx"]])


# 3. Label & condition-based filtering using loc (high-risk: qx > 0.05)
high_risk = df.loc[df["Mortality_qx"] > 0.05, ["Age_Group", "Alive_lx", "Mortality_qx"]]
print("\n--- High-Risk Brackets (qx > 5%) ---")
print(high_risk)


# 4. Combining 2 conditions with & ( Ages 40-59 OR qx between 2% and 6%)
mid_tier = df.loc[(df["Mortality_qx"] >= 0.02) & (df["Mortality_qx"] <= 0.06)]
print("\n--- Mid-Tier Risk Brackets (2% <= qx <= 6%) ---")
print(mid_tier)
