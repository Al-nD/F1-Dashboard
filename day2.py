import os
import fastf1
import matplotlib.pyplot as plt

cache_dir = "cache"
os.makedirs(cache_dir, exist_ok=True)
fastf1.Cache.enable_cache(cache_dir)

session = fastf1.get_session(2024, "Italian Grand Prix", "R")
session.load()

laps = session.laps
verstappen_laps = laps.pick_driver("VER")
fig, ax = plt.subplots(figsize=(10, 6))

ax.plot(
    verstappen_laps["LapNumber"],
    verstappen_laps["LapTime"].dt.total_seconds(),
    marker='o',
    linestyle='-',
    label="VER"
)

# 6. Color by compound
for _, lap in verstappen_laps.iterrows():
    ax.scatter(
        lap["LapNumber"],
        lap["LapTime"].total_seconds(),
        c={"SOFT": "red", "MEDIUM": "yellow", "HARD": "white"}[lap["Compound"]],
        edgecolors="black",
        s=80,
        zorder=3
    )

ax.set_title("Max Verstappen Lap Times - 2024 Italian GP")
ax.set_xlabel("Lap Number")
ax.set_ylabel("Lap Time (s)")
ax.legend()
ax.grid(True)

plt.show()