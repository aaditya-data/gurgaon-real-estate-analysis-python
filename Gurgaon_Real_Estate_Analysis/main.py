import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("data.csv")
# print(df.head())
# print(df.info())

# Data Cleaning
df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
df = df.drop_duplicates()

# Numeric column cleaning
df["price"]= df["price"].astype(str).str.replace(",", "").astype(float)
df["area"]= df["area"].astype(str).str.replace(",", "").astype(int)
df["rate_per_sqft"]= df["rate_per_sqft"].astype(str).str.replace(",", "").astype(int)

# Categorical column cleaning
df["status"] = df["status"].str.strip().str.lower()
df["rera_approval"] = df["rera_approval"].str.strip().str.lower().map({"approved by rera": True, "not approved by rera": False})
df["flat_type"] = df["flat_type"].str.strip().str.lower()
df = df.drop_duplicates()

# print(df)
# print(df.info())

# Question 1: Which is the costliest flat in the dataset?
costliest_flat = df.loc[df["price"].idxmax()]
print(costliest_flat)

#Question 2: Which locality has the highest average price?
highest_avg_price_locality = df.groupby("locality")["price"].mean().idxmax()
print(highest_avg_price_locality)

#Question 3: Which locality has the highest rate per sqft?
highest_rate_locality = df.groupby("locality")["rate_per_sqft"].mean().idxmax()
print(highest_rate_locality)

#Question 4: Do ready-to-move properties cost more than under-construction properties?
ready_to_move_avg_price = df[df["status"] == "ready to move"]["price"].mean()
under_construction_avg_price = df[df["status"] == "under construction"]["price"].mean()
if ready_to_move_avg_price > under_construction_avg_price:
    print("Ready-to-move properties cost more than under-construction properties.")
else:
    print("Under-construction properties cost more than ready-to-move properties.")

#Question 5: Do RERA-approved properties command a price premium?
rera_approved_avg_price = df[df["rera_approval"] == True]["price"].mean()
rera_not_approved_avg_price = df[df["rera_approval"] == False]["price"].mean()
if rera_approved_avg_price > rera_not_approved_avg_price:
    print("RERA-approved properties command a price premium.")
else:
    print("RERA-approved properties do not command a price premium.")
    
#Question 6: How does area (sqft) impact property price?
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x="area", y="price", hue="status")
plt.xlabel("Area (sqft)")
plt.ylabel("Price")
plt.title("Impact of Area on Property Price")
plt.savefig("impact_of_area_on_property_price.png")
plt.show()

#Question 7: Which BHK configuration is the most expensive on average?
most_expensive_bhk = df.groupby("flat_type")["price"].mean().idxmax()
print(most_expensive_bhk)

#Question 8: Which property type (Apartment, Floor, Plot) is the costliest?
costliest_property_type = df.groupby("property_type")["price"].mean().idxmax()
print(costliest_property_type)

#Question 9: Do certain builders or companies consistently price higher?
certain_builders_avg_price = df.groupby("builder_name")["price"].mean().sort_values(ascending=False)
print(certain_builders_avg_price.head(10))

#Question 10: Are larger homes always more expensive per square foot?
larger_homes_avg_rate = df.groupby("area")["rate_per_sqft"].mean().sort_index()
plt.figure(figsize=(10, 6))
sns.lineplot(data=larger_homes_avg_rate)
plt.xlabel("Area (sqft)")
plt.ylabel("Average Rate per Sqft")
plt.title("Average Rate per Sqft vs Area")
plt.savefig("average_rate_per_sqft_vs_area.png")
plt.show()




