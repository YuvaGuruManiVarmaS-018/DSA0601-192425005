# pyrefly: ignore[missing-import]
import numpy as np
import pandas as pd
# pyrefly: ignore[missing-import]
import matplotlib.pyplot as plt

df = pd.read_csv("EV_Charging_Sessions.csv").sort_values("Start_Hour")
theta = np.deg2rad(df["Start_Hour"] / 24 * 360)

# Radial (polar) bar chart
fig, ax = plt.subplots(subplot_kw={"projection": "polar"})
ax.bar(theta, df["Energy_kWh"], width=np.deg2rad(12), edgecolor="black")
ax.set_theta_zero_location("N")
ax.set_theta_direction(-1)
ax.set_xticks(np.deg2rad(np.arange(0, 360, 45)))
ax.set_xticklabels([f"{h:02d}:00" for h in range(0, 24, 3)])
ax.set_title("Radial Bar Chart: Energy vs Start Hour", pad=15)
plt.savefig("q1_radial_bar_chart.png", bbox_inches="tight")

# Cartesian bar chart
fig, ax = plt.subplots()
ax.bar(df["Start_Hour"], df["Energy_kWh"], edgecolor="black")
ax.set_xlabel("Start Hour")
ax.set_ylabel("Energy (kWh)")
ax.set_title("Cartesian Bar Chart: Energy vs Start Hour")
plt.savefig("q1_cartesian_bar_chart.png", bbox_inches="tight")
plt.show()

print("Radial view shows the 24-hour daily cycle more clearly (00:00 wraps back).")
