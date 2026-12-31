import numpy as np

def calculate_displacements(latitudes, longitudes):
    lat_diff = np.diff(latitudes)
    lon_diff = np.diff(longitudes)

    return lat_diff, lon_diff