import fastf1
import matplotlib.pyplot as plt

# Enable cache
fastf1.Cache.enable_cache('cache')

# Pick a race session
session = fastf1.get_session(2024, "Italian Grand Prix", "R")
session.load()

# Choose drivers (FIA 3-letter codes)
driver1 = "VER"   # Verstappen
driver2 = "LEC"   # Leclerc

# Get laps for each driver (quicklaps = valid flying laps)
laps1 = session.laps.pick_driver(driver1).pick_quicklaps()
laps2 = session.laps.pick_driver(driver2).pick_quicklaps()

# --- Plot Lap Times ---
plt.figure(figsize=(10, 6))
plt.plot(laps1["LapNumber"], laps1["LapTime"].dt.total_seconds(), marker='o', label=driver1)
plt.plot(laps2["LapNumber"], laps2["LapTime"].dt.total_seconds(), marker='o', label=driver2)

plt.xlabel("Lap Number")
plt.ylabel("Lap Time (s)")
plt.title(f"Lap Time Comparison - {driver1} vs {driver2} ({session.event['EventName']} {session.event.year})")
plt.legend()
plt.grid(True)
plt.show()

# --- Plot Tire Strategies ---
fig, ax = plt.subplots(figsize=(10, 2))

for drv, laps, color in [(driver1, laps1, "red"), (driver2, laps2, "blue")]:
    stints = laps.groupby(["Stint", "Compound"])["LapNumber"].agg(["min", "max"]).reset_index()
    for _, stint in stints.iterrows():
        ax.plot([stint["min"], stint["max"]], [drv, drv], color=color, linewidth=6, label=f"{drv} {stint['Compound']}")

ax.set_title("Tire Stints")
ax.set_xlabel("Lap Number")
ax.set_ylabel("Driver")
ax.legend()
plt.show()
