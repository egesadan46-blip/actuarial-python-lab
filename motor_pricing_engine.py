import numpy as np
import pandas as pd

# 1. Create a DataFrame with 5 policies
policies= pd.DataFrame ({
    "Policy_ID":["POL-100", "POL-101", "POL-102", "POL-103", "POL-104"],
    "Motor_ID":["Toyota", "Mitsubishi", "Scania", "Isuzu", "MAN"],
    "Driver_Age":[22, 54, 63, 24, 41],
    "Policy_Date":["2026-02-15", "2026-04-14", "2026-08-20", "2026-05-25", "2026-12-01"],
    "Motor_Price":[1200000, 2500000, 17100000, 15000000, 13000000],
})

# 2. Calculate the Base Premium (4% of Motor Price)
policies["Base_Premium"] = policies["Motor_Price"]* 0.04


# 3. 15% surcharge on drivers below 25 years to get Final_Premium 
policies["Final_Premium"] = np.where(
      policies["Driver_Age"] < 25,
      policies["Base_Premium"] * 1.15,
      policies["Base_Premium"]
)

 
# 4. Print the final table and the Final_Premium
print(policies)
print("\nTotal Final Premium (KES):", policies["Final_Premium"] . sum())