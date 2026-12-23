import pandas as pd
import seaborn as sns
# pyrefly: ignore[missing-import]
import matplotlib.pyplot as plt

df = pd.read_csv("Air_Quality_Index.csv")
matrix = df.set_index("Station")[["PM2_5", "PM10", "NO2"]]
print(matrix)

sns.heatmap(matrix, annot=True, fmt="d", cmap="viridis")
plt.title("Pollutant Levels Heatmap (Station x Pollutant)")
plt.savefig("q2_pollutant_heatmap_viridis.png", bbox_inches="tight")
plt.show()

print("Sequential 'viridis' changes smoothly from dark to bright and is colorblind-safe,")
print("unlike rainbow 'jet' which creates false boundaries and uneven brightness.")
