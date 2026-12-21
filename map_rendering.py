import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
import cartopy.crs as ccrs
import cartopy.feature as cfeature
from typing import cast
from cartopy.mpl.geoaxes import GeoAxes
from adjustText import adjust_text
import numpy as np

import data_import
import hurricane_category

filename = input("Enter Filename (csv): ")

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

fig, ax = plt.subplots(figsize=(12, 8), layout="compressed", subplot_kw={"projection": ccrs.PlateCarree()})
ax = cast(GeoAxes, ax)

ax.add_feature(cfeature.LAND)
ax.add_feature(cfeature.OCEAN)
ax.add_feature(cfeature.COASTLINE)

lon_span = max(longitudes) - min(longitudes)
lat_span = max(latitudes) - min(latitudes)
padding = max(max(lon_span, lat_span) * 0.5, 0.05)
boundaries = [min(longitudes) - padding, max(longitudes) + padding, min(latitudes) - padding, max(latitudes) + padding]
ax.set_extent(boundaries)

scatter_points = ax.scatter(longitudes, latitudes, c = colors, s = 100, edgecolors = "black", linewidths = 0.8, zorder = 3)

ax.plot(longitudes, latitudes, color='black', linestyle='-', linewidth = 0.8, zorder = 2)
intp_longitudes = []
intp_latitudes = []

for i in range(len(longitudes) - 1):
    intp_longitudes.extend(np.linspace(longitudes[i], longitudes[i + 1], 20))
    intp_latitudes.extend(np.linspace(latitudes[i], latitudes[i + 1], 20))

gl = ax.gridlines(crs=ccrs.PlateCarree(), draw_labels=True, linewidth=0.5, color="gray", alpha=0.5,
             linestyle="--", x_inline=False, y_inline=False, dms=False)

gl.top_labels = False
gl.right_labels = False

ax.set_title("Task 2.3 Hurricane Tracking")

texts = []
for i, speed in enumerate(wind_speeds):
    texts.append(ax.text(
        longitudes[i],
        latitudes[i],
        f"{speed} km/h",
        fontsize = 9,
        fontweight = "bold",
        ha = "center",
        va = "center",
        zorder = 4
    ))

legend_handles = []
for key, (wind_speed, color) in hurricane_category.hurricane_legend.items():
    legend_handles.append(Line2D([], [], marker = "o", markerfacecolor = color, markeredgecolor= "black",
                                 markersize = 10, linestyle = "None", label = key))

ax.legend(
    handles=legend_handles,
    title="Saffir-Simpson Scale",
    loc="center left",
    bbox_to_anchor=(1.05, 0.5),
    borderaxespad=0,
    fontsize=10,
    framealpha=1.0,
)

adjust_text(texts, x = intp_longitudes, y = intp_latitudes, objects = scatter_points, ax = ax, ensure_inside_axes = True,
            expand = (1.2, 1.4), force_static = (0.3, 0.5))
plt.show()