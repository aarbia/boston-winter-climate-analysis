# -*- coding: utf-8 -*-
"""
Created on Wed Nov 12 15:59:50 2025

@author: alexa
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Values that mean "missing" in NOAA buoy files
missing_vals = ["MM", 99, 99.0, 99.00, 999, 999.0, 999.00]
# Only data i want to keep
cols_to_keep = ['DATE', 'WTMP', 'WSPD']

#2015
# Load buoy file
filePath = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2015.txt'
buoy15 = pd.read_csv(filePath,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2016
# Load buoy file
filePath = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2016.txt'
buoy16 = pd.read_csv(filePath,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2017
# Load buoy file
filePath = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2017.txt'
buoy17 = pd.read_csv(filePath,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2018
# Load buoy file
filePath = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2018.txt'
buoy18 = pd.read_csv(filePath,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2019
# Load buoy file
filePath = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2019.txt'
buoy19 = pd.read_csv(filePath,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2020
# Load buoy file
filePath = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2020.txt'
buoy20 = pd.read_csv(filePath,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2021
# Load buoy file
filePath1 = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2021.txt'
buoy21 = pd.read_csv(filePath1,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2022
# Load buoy file
filePath2 = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2022.txt'
buoy22 = pd.read_csv(filePath2,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2023
# Load buoy file
filePath3 = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2023.txt'
buoy23 = pd.read_csv(filePath3,
                   delim_whitespace=True,
                   na_values=missing_vals)
#2024
# Load buoy file
filePath4 = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/44013h2024.txt'
buoy24 = pd.read_csv(filePath4,
                   delim_whitespace=True,
                   na_values=missing_vals)

combined_buoy = pd.concat([buoy15, buoy16, buoy17, buoy18, buoy19, buoy20, buoy21, buoy22, buoy23, buoy24])

# Create the DATE column
combined_buoy['DATE'] = pd.to_datetime(dict(
    year=combined_buoy['#YY'],
    month=combined_buoy['MM'],
    day=combined_buoy['DD']
))

buoy_clean = combined_buoy[cols_to_keep]

daily_avgs = buoy_clean.groupby('DATE', as_index=False).agg({
    'WTMP': 'mean',
    'WSPD': 'mean'})

daily_avgs['WTMP'] = daily_avgs['WTMP'] * 9/5 +32

daily_avgs.to_csv("C:/Users/alexa/OneDrive/Documents/Intro data/final/buoy15to24.csv")

#loading csv data sets!
landDataFilePath = 'C:/Users/alexa/OneDrive/Documents/Intro data/final/LandData.csv'

landData = pd.read_csv(landDataFilePath)
landData = landData.drop('STATION', axis=1)
landData = landData.drop('NAME', axis=1)
landData['DATE'] = pd.to_datetime(landData['DATE'])

result = pd.merge(landData, daily_avgs, on='DATE')

result['Month'] = result['DATE'].dt.month
result['MonthName'] = result['DATE'].dt.strftime('%B')

def seasons(month):
    if month in [12, 1, 2]:
        return 'Winter'
    elif month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    else:
        return 'Fall'
    
result['Season'] = result['Month'].apply(seasons)

result['SnowSeason'] = result['Month'].isin([12, 1, 2, 3])

result.to_csv("C:/Users/alexa/OneDrive/Documents/Intro data/final/WeatherData.csv")

winter = result[result['SnowSeason'] == True].copy()
winter['Year'] = winter['DATE'].dt.year

winter_year_avgs = winter.groupby('Year').agg({
    'SNOW': ['sum', lambda x: (x > 0).sum()],
    'TAVG': 'mean',
    'WTMP': 'mean'}).reset_index()

winter_year_avgs.columns = [
    'Year',
    'Total Snowfall',
    'Snow Days',
    'Avg Air Temp',
    'Avg Ocean Temp'
]

winter_year_avgs['Avg Air Temp'] = winter_year_avgs['Avg Air Temp'].round(2)
winter_year_avgs['Avg Ocean Temp'] = winter_year_avgs['Avg Ocean Temp'].round(2)
winter_year_avgs['Total Snowfall'] = winter_year_avgs['Total Snowfall'].round(2)
winter_year_avgs['Year'] = winter_year_avgs['Year'].astype(int)

winter_yearly_display = winter_year_avgs.copy()
winter_yearly_display['Year'] = winter_yearly_display['Year'].astype(str)

fig, ax = plt.subplots()

# hide axes
fig.patch.set_visible(False)
ax.axis('off')
ax.axis('tight')

ax.table(
    cellText=winter_yearly_display.values, 
    colLabels=winter_yearly_display.columns, 
    loc='center', cellLoc='center')

fig.tight_layout()

plt.title('Yearly Averages')
plt.show()

# descriptive table

winter = result[result['SnowSeason'] == True].copy()
winter['Year'] = winter['DATE'].dt.year

stats = winter.groupby('Year').agg(
    Snow_min=('SNOW', 'min'),
    Snow_mean=('SNOW', 'mean'),
    Snow_max=('SNOW', 'max'),
    AirTemp_min=('TAVG', 'min'),
    AirTemp_mean=('TAVG', 'mean'),
    AirTemp_max=('TAVG', 'max'),
    OceanTemp_min=('WTMP', 'min'),
    OceanTemp_mean=('WTMP', 'mean'),
    OceanTemp_max=('WTMP', 'max')
).reset_index()

stats['Snow_min'] = stats['Snow_min'].round(2)
stats['Snow_mean'] = stats['Snow_mean'].round(2)
stats['Snow_max'] = stats['Snow_max'].round(2)
stats['AirTemp_min'] = stats['AirTemp_min'].round(2)
stats['AirTemp_mean'] = stats['AirTemp_mean'].round(2)
stats['AirTemp_max'] = stats['AirTemp_max'].round(2)
stats['OceanTemp_min'] = stats['OceanTemp_min'].round(2)
stats['OceanTemp_mean'] = stats['OceanTemp_mean'].round(2)
stats['OceanTemp_max'] = stats['OceanTemp_max'].round(2)

stats_display = stats.copy()
stats_display['Year'] = stats_display['Year'].astype(str)

fig, ax = plt.subplots(figsize=(12,6))

# hide axes
fig.patch.set_visible(False)
ax.axis('off')
ax.axis('tight')

ax.table(cellText=stats_display.values, colLabels=stats_display.columns, loc='center', cellLoc='center')
fig.tight_layout()

plt.title('Yearly Averages')
plt.show()