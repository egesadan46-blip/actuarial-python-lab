import pandas as pd

df = pd.DataFrame({
     "Age_Group": ["20-29", "30-39", "40-49", "50-59", "60-69", "70-79"],
     "Alive_lx":[100000, 99300, 97900, 95300, 90200, 81100],
     "Deaths_dx":[700, 1400, 2600, 5100, 9100, 14500]
})

df["Mortality_qx"] = (df["Deaths_dx"] / df["Alive_lx"]).round(4)
df["Survival_px"] = (1 - df["Mortality_qx"]).round(4)

print("--- Full Life Table with qx and px ---")
print(df)


younger_cohorts = df.iloc[0:3]
print("\n--- Younger Cohorts (iloc[0:3]) ---")
print(younger_cohorts[["Age_Group", "Mortality_qx"]])

high_risk = df.loc[df["Mortality_qx"] > 0.05, ["Age_Group", "Alive_lx", "Mortality_qx"]]
print("\n--- High-Risk Brackets (qx > 5%) ---")
print(high_risk)

mid_tier = df.loc[(df["Mortality_qx"] >= 0.02) & (df["Mortality_qx"] <= 0.06)]
print("\n--- Mid-Tier Risk Brackets (2% <= qx <= 6%) ---")
print(mid_tier)
