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
import hurricane_predictor

filename = input("Enter Filename (csv): ")

hurricane_data = data_import.read_data(filename)

latitudes = [hurricane["latitude"] for hurricane in hurricane_data]
longitudes = [hurricane["longitude"] for hurricane in hurricane_data]
wind_speeds = [hurricane["wind_speed"] for hurricane in hurricane_data]
pressures = [hurricane["pressure"] for hurricane in hurricane_data]
sstemps = [hurricane["sea_surface_temperature"] for hurricane in hurricane_data]
times = [hurricane["time"] for hurricane in hurricane_data]
observation_interval = (times[1] - times[0]) % 24
colors = []
predicted_colors = []
num_predictions = 4 # Can change num_predictions to other values for testing but, MATE requires 4.

lat_diff, lon_diff = hurricane_predictor.calculate_displacements(latitudes, longitudes)
avg_lat_weighted, avg_lon_weighted = hurricane_predictor.calculate_weighted_displacements(lat_diff,
                                                                                          lon_diff,
                                                                                          decay_factor=0.5) # Change decay factor to tune model
predicted_lats, predicted_lons = hurricane_predictor.predict_positions(latitudes[-1], longitudes[-1],
                                                                       avg_lat_weighted, avg_lon_weighted,
                                                                       num_predictions)

wind_speed_diff, atm_pressure_diff, sstemp_diff = hurricane_predictor.calculate_properties_diff(wind_speeds, pressures, sstemps)
avg_wind_speed_weighted, avg_atm_pressure_weighted, avg_sstemp_weighted = hurricane_predictor.calculate_weighted_properties(
        wind_speed_diff, atm_pressure_diff, sstemp_diff, decay_factor=0.5) # Decay factor testing with 0.5, can fine tune later

predicted_wind_speeds = hurricane_predictor.predict_properties(wind_speeds[-1], avg_wind_speed_weighted, num_predictions=num_predictions, damping_factor=0.8) # Testing with 0.8 rn, can fine tune later.
predicted_pressures = hurricane_predictor.predict_properties(pressures[-1], avg_atm_pressure_weighted, num_predictions=num_predictions, damping_factor=0.8) # Testing with 0.8 rn, can fine tune later.
predicted_sstemps = hurricane_predictor.predict_properties(sstemps[-1], avg_sstemp_weighted, num_predictions=num_predictions, damping_factor=0.8) # Testing with 0.8 rn, can fine tune later.

column_labels = ["Time", "Wind(km/h)", "Pressure(mb)", "SST(°C)"]
table_data = []

all_latitudes = np.concatenate((latitudes, predicted_lats))
all_longitudes = np.concatenate((longitudes, predicted_lons))

for i in range(num_predictions):
    forecast_time = (i + 1) * observation_interval

    table_data.append([
        f"+{forecast_time} hr",
        f"{predicted_wind_speeds[i]:.0f}",
        f"{predicted_pressures[i]:.0f}",
        f"{predicted_sstemps[i]:.1f}"])

# lists not really being used rn
# categories = [] 

for wind_speed in wind_speeds:
    category_name, color = hurricane_category.hurricane_category(wind_speed)
    # categories.append(category_name)
    colors.append(color)

for wind_speed in predicted_wind_speeds:
    category_name, color = hurricane_category.hurricane_category(wind_speed)
    predicted_colors.append(color)

fig, ax = plt.subplots(figsize=(12, 8), layout="compressed", subplot_kw={"projection": ccrs.PlateCarree()})
ax = cast(GeoAxes, ax)

ax.add_feature(cfeature.LAND)
ax.add_feature(cfeature.OCEAN)
ax.add_feature(cfeature.COASTLINE)

lon_span = max(all_longitudes) - min(all_longitudes)
lat_span = max(all_latitudes) - min(all_latitudes)
padding = max(max(lon_span, lat_span) * 0.5, 0.05)
boundaries = [min(all_longitudes) - padding, max(all_longitudes) + padding, min(all_latitudes) - padding, max(all_latitudes) + padding]
ax.set_extent(boundaries)

scatter_points = ax.scatter(longitudes, latitudes, c = colors, s = 100, edgecolors = "black", linewidths = 0.8, zorder = 3)
predicted_scatter_points = ax.scatter(predicted_lons, predicted_lats, facecolors = "none", s = 100, edgecolors = predicted_colors, linewidths = 2, zorder = 3)

predicted_lats_connector = all_latitudes[-num_predictions - 1:]
predicted_lons_connector = all_longitudes[-num_predictions - 1:]

ax.plot(longitudes, latitudes, color='black', linestyle='-', linewidth = 0.8, zorder = 2)
ax.plot(predicted_lons_connector, predicted_lats_connector, color='crimson', linestyle='--', linewidth = 1.5, zorder = 2)

intp_longitudes = []
intp_latitudes = []

for i in range(len(all_latitudes) - 1):
    intp_longitudes.extend(np.linspace(all_longitudes[i], all_longitudes[i + 1], 20))
    intp_latitudes.extend(np.linspace(all_latitudes[i], all_latitudes[i + 1], 20))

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

for i, speed in enumerate(predicted_wind_speeds):
    texts.append(ax.text(
        predicted_lons[i],
        predicted_lats[i],
        f"{speed:.0f} km/h",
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

legend_handles.append(Line2D([], [], linestyle = "-", label = "Observed Track", linewidth=1.5, color="black"))
legend_handles.append(Line2D([], [], marker = "o", markerfacecolor = "none", markeredgecolor= "black",
                                 markersize = 10, linestyle = "--", label = "Predicted Track", linewidth=1.5,
                                 markeredgewidth=2, color = "crimson"))

ax.legend(
    handles=legend_handles,
    title="Saffir-Simpson Scale & Hurricane Track",
    loc="center left",
    bbox_to_anchor=(1.05, 0.5),
    borderaxespad=0,
    fontsize=10,
    framealpha=1.0,
    handlelength=3
)

table = ax.table(cellText=table_data, colLabels=column_labels, cellLoc="center", colLoc="center", bbox=[1.05, 0.12, 0.37, 0.18], edges='closed')

adjust_text(texts, x = intp_longitudes, y = intp_latitudes, objects = scatter_points, ax = ax, ensure_inside_axes = True,
            expand = (1.2, 1.4), force_static = (0.3, 0.5))
plt.show()