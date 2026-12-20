hurricane_legend = {
    "Category 5": [252, "#A52A19"],
    "Category 4": [209, "#CC3322"],
    "Category 3": [178, "#CD7942"],
    "Category 2": [154, "#EAC444"],
    "Category 1": [119, "#FFFF66"],
    "Tropical Storm": [62, "#7DCE6B"],
    "Tropical Depression": [0, "#CDEECC"]
}

def hurricane_category(wind_speed):
    for key, category in hurricane_legend.items():
        if wind_speed >= category[0]:
            return key, category[1]

    return "Tropical Depression", "#CDEECC" # Just a fall back for now