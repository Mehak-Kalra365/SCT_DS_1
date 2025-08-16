import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Filter population data
population = df[df["Indicator Name"] == "Population, total"]

# Take 2020 data to get top 10
population_2020 = population[["Country Name", "Country Code", "2020"]].dropna()

# Remove regions/groups
exclude_keywords = [
    "World", "income", "region", "countries", "union",
    "Euro", "OECD", "Africa", "Asia", "Caribbean",
    "dividend", "IDA", "IBRD", "fragile", "America"
]
population_2020 = population_2020[
    ~population_2020["Country Name"].str.contains("|".join(exclude_keywords), case=False, na=False)
]

# Convert to numeric
population_2020["2020"] = pd.to_numeric(population_2020["2020"], errors="coerce")

# Get top 10 countries by 2020 population
top10 = population_2020.sort_values(by="2020", ascending=False).head(10)
top10_countries = top10["Country Name"].tolist()

# ---- Trend data for 1960–2020 ----
trend = population[population["Country Name"].isin(top10_countries)]
trend = trend.set_index("Country Name")
years = [str(y) for y in range(1960, 2021)]
trend = trend[years].transpose()

# ---- Plot ----
plt.figure(figsize=(12, 7))
for country in top10_countries:
    plt.plot(trend.index, trend[country], label=country)

plt.xlabel("Year")
plt.ylabel("Population")
plt.title("Population Growth (1960–2020) - Top 10 Countries")
plt.legend()
plt.grid(True)
plt.show()

