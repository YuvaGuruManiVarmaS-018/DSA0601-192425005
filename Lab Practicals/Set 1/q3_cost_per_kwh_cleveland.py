import pandas as pd
# pyrefly: ignore[missing-import]
import matplotlib.pyplot as plt

df = pd.read_csv("EV_Charging_Sessions.csv")
df["Cost_per_kWh"] = df["Cost_Rs"] / df["Energy_kWh"]
print(df[["Session_ID", "Station_City", "Charger_Type", "Cost_per_kWh"]].round(2))

avg = df.groupby("Station_City")["Cost_per_kWh"].mean().sort_values()
print("\nAverage (high to low):\n", avg[::-1].round(2))

plt.hlines(avg.index, 0, avg.values, color="grey")
plt.plot(avg.values, avg.index, "o", markersize=9)
for city, val in avg.items():
    plt.text(val + 0.3, city, f"{val:.2f}", va="center")

plt.xlim(0, avg.max() + 2.5)
plt.xlabel("Average Cost per kWh (Rs)")
plt.title("Cleveland Dot Plot: Avg Cost per kWh")
plt.savefig("q3_cost_per_kwh_cleveland.png", bbox_inches="tight")
plt.show()

print("Chennai is highest because all its sessions use Fast chargers.")
