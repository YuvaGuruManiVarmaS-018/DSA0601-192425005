import pandas as pd
import seaborn as sns
# pyrefly: ignore[missing-import]
import matplotlib.pyplot as plt

df = pd.read_csv("Air_Quality_Index.csv")
order = ["Good", "Satisfactory", "Poor", "Very Poor", "Severe"]
df["AQI_Category"] = pd.Categorical(df["AQI_Category"], categories=order, ordered=True)

counts = df["AQI_Category"].value_counts().sort_index()
print(counts)
print("\n", df[["Station", "Month", "AQI_Category"]].sort_values("AQI_Category"))

sns.barplot(x=counts.index, y=counts.values, hue=counts.index,
            palette="Reds", dodge=False, legend=False, edgecolor="black")
plt.title("Readings by AQI Category (Ordered)")
plt.xlabel("AQI Category")
plt.ylabel("Count")
plt.yticks([0, 1, 2])
plt.xticks(rotation=15)
plt.savefig("q3_aqi_category_ordered.png", bbox_inches="tight")
plt.show()

print("Severe/Very Poor/Poor occur in winter (Nov-Jan); Good/Satisfactory in monsoon (Jun-Aug).")
