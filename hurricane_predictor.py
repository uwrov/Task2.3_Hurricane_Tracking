import numpy as np

def calculate_displacements(latitudes, longitudes):
    lat_diff = np.diff(latitudes)
    lon_diff = np.diff(longitudes)

    return lat_diff, lon_diff

def calculate_weighted_displacements(lat_diff, lon_diff, decay_factor):
    exponents = np.arange(len(lat_diff) - 1, -1, -1)
    weights = decay_factor ** exponents

    avg_lat_weighted = np.average(lat_diff, weights=weights)
    avg_lon_weighted = np.average(lon_diff, weights=weights)

    return avg_lat_weighted, avg_lon_weighted
