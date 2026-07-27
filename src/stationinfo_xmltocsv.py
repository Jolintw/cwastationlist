# -*- coding: utf-8 -*-
import xml.etree.ElementTree as ET
from pathlib import Path

def autoNonetostr(value):
    if value is None:
        return ""
    else:
        return value

savepath = Path("./output")
savepath.mkdir(exist_ok=True)
    
# downloaddate = "20230706"
# name = "cwbstation" 
# name = "autostation"
# tree = ET.parse("../data/" + name + downloaddate + ".xml")
filename = {"cwa":"C-B0074-001.xml", "auto":"C-B0074-002.xml"}
name = {"cwa":"cwastation", "auto":"autostation"}
station_type = "auto" # "cwa", "auto"
tree = ET.parse("data/" + filename[station_type])
root = tree.getroot()
stations = root.findall("./*/*/{*}data/{*}stationsStatus/")

stations_dict = {}
for element in stations[0].findall("*"):
    key = element.tag.split("}")[-1]
    stations_dict[key] = []
    
for station in stations:
    for element in station.findall("*"):
        key = element.tag.split("}")[-1]
        text = element.text
        text = autoNonetostr(text)
        text = text.replace("\n", "")
        text = text.replace(",", "")
        stations_dict[key].append(text)
        
        
datalength = len(stations_dict[key])
"""
keys = stations_dict.keys()
lines = []

# header
line = ""
for i_key, key in enumerate(keys):
    line += (key + ",")
    if i_key == len(keys) - 1: #the end of a line
        line = line[:-1] + "\n"
lines.append(line)

# context
for i in range(datalength):
    line = ""
    for i_key, key in enumerate(keys):
        value = stations_dict[key]
        line += (value[i] + ",")
        if i_key == len(keys) - 1: #the end of a line
            line = line[:-1] + "\n"
    if i == datalength - 1: #the end of file
        line = line[:-2]
    lines.append(line)
    
f = open("../data/" + name + downloaddate + ".csv", 'w')
f.writelines(lines)
f.close()
"""
###### no chinese
keys = ["StationID", "StationNameEN", "StationAltitude", "StationLongitude", "StationLatitude"]
lines = []

# header
line = ""
for i_key, key in enumerate(keys):
    line += (key + ",")
    if i_key == len(keys) - 1: #the end of a line
        line = line[:-1] + "\n"
lines.append(line)

# context
for i in range(datalength):
    line = ""
    for i_key, key in enumerate(keys):
        value = stations_dict[key]
        line += (value[i] + ",")
        if i_key == len(keys) - 1: #the end of a line
            line = line[:-1] + "\n"
    if i == datalength - 1: #the end of file
        line = line[:-2]
    lines.append(line)


f = open(savepath / (name[station_type] + "ENonly.csv"), 'w')
f.writelines(lines)
f.close()