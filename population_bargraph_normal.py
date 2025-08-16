import pandas as pd
import matplotlib.pyplot as plt
# Load dataset (skip metadata rows)
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Step 1: Filter for Population, total
population = df[df["Indicator Name"] == "Population, total"]

# Step 2: Select only needed columns
population_2020 = population[["Country Name", "Country Code", "2020"]].dropna()

# Step 3: Exclude aggregates (regions, groups, unions etc.)
exclude_keywords = [
    "World", "income", "region", "countries", "union",
    "Euro", "OECD", "Africa", "Asia", "Caribbean",
    "dividend", "IDA", "IBRD", "fragile",
    "North America", "South America", "Latin America"
]
population_2020 = population_2020[
    ~population_2020["Country Name"].str.contains("|".join(exclude_keywords), case=False, na=False)
]

# Step 4: Rename some official names
rename_dict = {
    "Russian Federation": "Russia",
    "United States": "USA",
    "Egypt, Arab Rep.": "Egypt",
    "Iran, Islamic Rep.": "Iran",
    "Venezuela, RB": "Venezuela",
    "Yemen, Rep.": "Yemen",
    "Gambia, The": "Gambia",
    "Kyrgyz Republic": "Kyrgyzstan",
    "Syrian Arab Republic": "Syria",
    "Lao PDR": "Laos",
    "Hong Kong SAR, China": "Hong Kong",
    "Macao SAR, China": "Macao",
    "West Bank and Gaza": "Palestine",
    "Czechia": "Czech Republic"
}
population_2020["Country Name"] = population_2020["Country Name"].replace(rename_dict)

# Step 5: Convert to numeric
population_2020["2020"] = pd.to_numeric(population_2020["2020"], errors="coerce")

# Step 6: Sort and get top 10
top10_population = population_2020.sort_values(by="2020", ascending=False).head(10)

print(top10_population)
# Bar chart for top 10 population countries
plt.figure(figsize=(10,6))
plt.bar(top10_population["Country Name"], top10_population["2020"])
plt.xticks(rotation=45)
plt.xlabel("Country")
plt.ylabel("Population (2020)")
plt.title("Top 10 Most Populated Countries (2020)")
plt.tight_layout()
plt.show()




