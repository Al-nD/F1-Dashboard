import fastf1
from fastf1 import plotting
import matplotlib.pyplot as plt

fastf1.Cache.enable_cache('cache')

session = fastf1.get_session(2024, 'British Grand Prix', 'R')  
session.load()
plotting.setup_mpl()  # nice F1-style colors
laps = session.laps
print(laps.head())  # see columns like LapTime, Driver, TyreLife

lec = laps.pick_driver('LEC')
ver = laps.pick_driver('VER')

fig, ax = plt.subplots()
ax.plot(lec['LapNumber'], lec['LapTime'], label='Leclerc')
ax.plot(ver['LapNumber'], ver['LapTime'], label='Verstappen')

ax.set_xlabel('Lap Number')
ax.set_ylabel('Lap Time (s)')
ax.legend()
plt.show()