import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

import data_import
import hurricane_category

filename = input("Enter Filename (csv)")

hurricane_data = data_import.read_data(filename)

latitudes = [hurricane["latitude"] for hurricane in hurricane_data]
longitudes = [hurricane["longitude"] for hurricane in hurricane_data]
wind_speeds = [hurricane["wind_speed"] for hurricane in hurricane_data]
colors = []

# lists not really being used rn
# times = [hurricane["time"] for hurricane in hurricane_data]
# categories = [] 

for wind_speed in wind_speeds:
    category_name, color = hurricane_category.hurricane_category(wind_speed)
    # categories.append(category_name)
    colors.append(color)

fig, ax = plt.subplots(figsize = (10,8))
ax.scatter(longitudes, latitudes, c = colors, s = 100, edgecolors = "black", linewidths = 0.8, zorder = 3)

ax.plot(longitudes, latitudes, color='black', linestyle='-', linewidth = 0.8, zorder = 2)

ax.set_xlabel("Longitude")
ax.set_ylabel("Latitude")

ax.grid(True, which='both', color='gray', linestyle='--', linewidth=0.5, alpha=0.7)
ax.tick_params(top=True, right=True, labelbottom=True, labelleft=True)

ax.set_title("Task 2.3 Hurricane Tracking")

for i, speed in enumerate(wind_speeds):
    ax.annotate(
        f"{speed} km/h", 
        (longitudes[i], latitudes[i]), 
        textcoords="offset points",
        xytext=(6, 6),
        ha='left', 
        va='bottom',
        fontsize=9,
        fontweight = "bold"
    )

legend_handles = []
for key, (wind_speed, color) in hurricane_category.hurricane_legend.items():
    legend_handles.append(Line2D([], [], marker = "o", markerfacecolor = color, markeredgecolor= "black",
                                 markersize = 10, linestyle = "None", label = key))

ax.legend(handles = legend_handles, title = "Saffir-Simpson Scale", loc = "lower right",
          fontsize = 10, framealpha = 0.9)
plt.tight_layout()
plt.show()