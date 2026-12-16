import pandas as pd

mortality_df = pd.DataFrame({
     "Age_Group": ["20-29", "30-39", "40-49"],
     "Alive_lx": [100000, 99300, 97900],
     "Deaths_dx": [700, 1400, 2600]
})
print("---DataFrame---")
print(mortality_df)


annuity_rates =pd.Series(
    [0.05, 0.08, 0.10],
    index=["Conservative", "Balanced", "Aggressive"],
    name="Discount_Rates"
)
print("\n--- Series ---")
print(annuity_rates)


mortality_df.to_csv("sample_mortality.csv", index=False)
loaded_df = pd.read_csv("sample_mortality.csv")
print("\n--- Loaded from CSV ---")
print(loaded_df.head())