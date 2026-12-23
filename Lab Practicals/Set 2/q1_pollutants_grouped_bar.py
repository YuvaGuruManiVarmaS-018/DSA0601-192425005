import pandas as pd
import seaborn as sns
# pyrefly: ignore[missing-import]
import matplotlib.pyplot as plt

df = pd.read_csv("Air_Quality_Index.csv")
df_long = df.melt(id_vars=["City", "Station"], value_vars=["PM2_5", "PM10", "NO2"],
                  var_name="Pollutant", value_name="Level")

print("PM2.5 > 60:", df[df["PM2_5"] > 60]["Station"].tolist())
print("Any pollutant > 60:", df_long[df_long["Level"] > 60]["Station"].unique().tolist())

ax = sns.barplot(data=df_long, x="Station", y="Level", hue="Pollutant", palette="Set2")
ax.axhline(60, color="red", linestyle="--", label="60 µg/m³ limit")
plt.title("Pollutant Levels by Station")
plt.ylabel("Concentration (µg/m³)")
plt.xticks(rotation=20)
plt.legend()
plt.savefig("q1_pollutants_grouped_bar.png", bbox_inches="tight")
plt.show()
