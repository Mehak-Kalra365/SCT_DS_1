import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import plotly.express as px

# -------------------------
# STEP 1: Load Dataset
# -------------------------
df = pd.read_csv("API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv", skiprows=4)

# Filter for population total
population = df[df["Indicator Name"] == "Population, total"]

# Select needed columns
population_2020 = population[["Country Name", "Country Code", "2020"]].dropna()

# Exclude unwanted groups
exclude_keywords = [
    "World", "income", "region", "countries", "union",
    "Euro", "OECD", "Africa", "Asia", "Caribbean",
    "dividend", "IDA", "IBRD", "fragile", "America"
]
population_2020 = population_2020[
    ~population_2020["Country Name"].str.contains("|".join(exclude_keywords), case=False, na=False)
]

# Convert population to numeric
population_2020["2020"] = pd.to_numeric(population_2020["2020"], errors="coerce")

# Get Top 10 most populous countries
top10_population = population_2020.sort_values(by="2020", ascending=False).head(10)

# -------------------------
# STEP 2: Matplotlib Graph (Beautiful Static)
# -------------------------
plt.style.use("dark_background")  # Dark theme

fig, ax = plt.subplots(figsize=(12, 7))

# Gradient colors
colors = plt.cm.viridis(np.linspace(0.2, 0.8, len(top10_population)))

# Plot bars
bars = ax.bar(top10_population["Country Name"], top10_population["2020"], color=colors)

# Add values on top of bars (in Millions/Billions)
for bar, value in zip(bars, top10_population["2020"]):
    ax.text(
        bar.get_x() + bar.get_width()/2, bar.get_height(),
        f"{value/1e9:.2f}B" if value > 1e9 else f"{value/1e6:.1f}M",
        ha="center", va="bottom", fontsize=10, fontweight="bold", color="white"
    )

# Titles and labels
ax.set_title("Top 10 Most Populous Countries (2020)", fontsize=16, fontweight="bold", pad=20)
ax.set_ylabel("Population", fontsize=12)
ax.set_xlabel("Country", fontsize=12)

plt.xticks(rotation=45, ha="right", fontsize=10)
plt.tight_layout()
plt.show()

# -------------------------
# STEP 3: Interactive Graph (Plotly)
# -------------------------
fig = px.bar(
    top10_population,
    x="Country Name", y="2020",
    title="🌍 Top 10 Most Populous Countries (2020)",
    text=top10_population["2020"]/1e6,
    labels={"2020": "Population"},
    color="Country Name"
)

# Style tweaks
fig.update_traces(texttemplate='%{text:.1f}M', textposition='outside')
fig.update_layout(
    xaxis_tickangle=-45,
    title_font_size=20,
    plot_bgcolor="black",
    paper_bgcolor="black",
    font=dict(color="white")
)

fig.show()
