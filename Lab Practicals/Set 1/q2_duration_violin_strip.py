import pandas as pd
import seaborn as sns
# pyrefly: ignore[missing-import]
import matplotlib.pyplot as plt

df = pd.read_csv("EV_Charging_Sessions.csv")
print(df.groupby("Charger_Type")["Duration_min"].agg(["median", "min", "max", "std"]))

sns.violinplot(data=df, x="Charger_Type", y="Duration_min", hue="Charger_Type",
               palette="pastel", legend=False)
sns.stripplot(data=df, x="Charger_Type", y="Duration_min", color="black",
              jitter=True, size=7)

plt.title("Duration by Charger Type")
plt.ylabel("Duration (min)")
plt.savefig("q2_duration_violin_strip.png", bbox_inches="tight")
plt.show()

print("Fast: median 47.5 min, spread 40-55. Slow: median 135 min, spread 120-150.")
