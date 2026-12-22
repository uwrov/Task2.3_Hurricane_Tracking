import matplotlib.pyplot as plt

def eye_calculator(a_x, a_y, b_x, b_y, eye_x, eye_y):

    lat_a = float(input("Please input the Latitude of reference A, make it negative if South: "))
    lon_a = float(input("Please input the Longitude of reference A, make it negative if West: "))
    lat_b = float(input("Please input the Latitude of reference B, make it negative if South: "))
    lon_b = float(input("Please input the Latitude of reference B, make it negative if West: "))

    x_total_diff = b_x - a_x
    x_eye_diff = eye_x - a_x
    y_total_diff = b_y - a_y
    y_eye_diff = eye_y - a_y

    x_ratio = x_eye_diff / x_total_diff
    y_ratio = y_eye_diff / y_total_diff

    eye_lat = lat_a + y_ratio * (lat_b - lat_a)
    eye_lon = lon_a + x_ratio * (lon_b - lon_a)

    return eye_lat, eye_lon

def dd_to_dms(lat, lon):
    if lat > 0:
        lat_hemisphere = "N"
    else:
        lat_hemisphere = "S"

    if lon > 0:
        lon_hemisphere = "E"
    else:
        lon_hemisphere = "W"

    lat_total = round(abs(lat) * 3600)
    lon_total = round(abs(lon) * 3600)

    lat_deg = lat_total // 3600
    lat_min = (lat_total % 3600) // 60
    lat_sec = lat_total % 60

    lon_deg = lon_total // 3600
    lon_min = (lon_total % 3600) // 60
    lon_sec = lon_total % 60

    lat_dms = f"{lat_deg}°{lat_min:02d}′{lat_sec:02d}″ {lat_hemisphere}"
    lon_dms = f"{lon_deg}°{lon_min:02d}′{lon_sec:02d}″ {lon_hemisphere}"

    return lat_dms, lon_dms


filename = input("File name of image (path if not in the same dir): ")
img = plt.imread(filename)

fig, ax = plt.subplots(figsize=(12, 8))

ax.imshow(img)
ref_a, ref_b, eye = plt.ginput(3, 0, True) #Currently crashes when stopped early, need to fix later
eye_x, eye_y = eye
a_x, a_y = ref_a
b_x, b_y = ref_b

xcoords = [a_x, b_x]
ycoords = [a_y, b_y]

ax.scatter(xcoords, ycoords, marker = "o", s = 100, facecolors = "none", edgecolors = "lime", linewidths = 1.5, zorder = 3)
ax.scatter(eye_x, eye_y, marker = "+", s = 200, color = "red", linewidths = 2, zorder = 4)
ax.axhline(eye_y, color = "red", linestyle = "--", linewidth = 1, alpha = 0.7, zorder = 2)
ax.axvline(eye_x, color = "red", linestyle = "--", linewidth = 1, alpha = 0.7, zorder = 2)

eye_lat, eye_lon = eye_calculator(a_x, a_y, b_x, b_y, eye_x, eye_y)
lat_dms, lon_dms = dd_to_dms(eye_lat, eye_lon)

print(f"Eye Latitude: {lat_dms}, Eye Longitude: {lon_dms}")
plt.show()