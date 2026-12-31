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

# num_predictions has a default value of 4 because that is what MATE requires.
# For testing and code quality purposes I'm making this a changable parameter.
def predict_positions(last_lat, last_lon, weighted_lat_diff, weighted_lon_diff, num_predictions = 4):
    intervals = np.arange(1, num_predictions + 1)
    predicted_lats = last_lat + weighted_lat_diff * intervals
    predicted_lons = last_lon + weighted_lon_diff * intervals

    return predicted_lats, predicted_lons

