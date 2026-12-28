import json

color_file = "src/utils/color.json"

def set_color(color):
    color_file_open = open(color_file, "r", encoding="utf-8")
    color_data = json.load(color_file_open)
    
    if color:
        return color_data[color]