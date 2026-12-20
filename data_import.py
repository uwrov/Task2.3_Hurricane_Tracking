import csv

def read_data(filename):
    hurricane_data = []

    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            time = int(row["Time"])
            lat_dm = row["Latitude"].split(';')
            latitude = dm_to_dd(lat_dm[0], lat_dm[1], lat_dm[2])
            lon_dm = row["Longitude"].split(';')
            longitude = dm_to_dd(lon_dm[0], lon_dm[1], lon_dm[2])
            wind_speed = int(row["Wind Speed"])
            pressure = int(row["Pressure"])
            sea_surface_temperature = float(row["Sea Surface Temperature"])

            hurricane_data.append({
                "time": time,
                "latitude": latitude,
                "longitude": longitude,
                "wind_speed": wind_speed,
                "pressure": pressure,
                "sea_surface_temperature": sea_surface_temperature
                })

        return hurricane_data

def dm_to_dd(degree, minute, hemisphere):
    dd = float(degree) + float(minute) / 60
    if hemisphere == "S" or hemisphere == "W":
        return dd * -1
    return dd