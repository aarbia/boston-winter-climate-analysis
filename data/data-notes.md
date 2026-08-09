# Data Notes

This project uses two NOAA data sources to examine Boston winter conditions from 2015–2024, offshore buoy observations and land-based weather observations from Boston Logan International Airport.

## Buoy Data

Offshore observations were collected from NOAA buoy data (buoy 44013).

### Variables Used

| Variable | Description | Unit |
| -------- | ----------- | ---- |
| `#YY` | Year | — |
| `MM` | Month | — |
| `DD` | Day | — |
| `WSPD` | Wind speed | m/s |
| `WTMP` | Sea surface temperature | °C |
| `ATMP` | Air temperature | °C |

`WTMP` was the primary buoy variable used in the analysis to examine sea surface temperature.

`ATMP` was retained as an additional atmospheric measurement and can be compared with land-based air temperature observations.

---

## Land Weather Data

Land-based observations were collected from the station at Boston Logan International Airport, MA, US. 

### Variables

| Variable | Description | Unit |
| -------- | ----------- | ---- |
| `AWND` | Average wind speed | m/s |
| `PRCP` | Precipitation | inches |
| `SNOW` | Snowfall | inches |
| `TAVG` | Average temperature | °F |

### Weather Indicators

The dataset also contains NOAA extreme weather indicators, also recorded at Boston Logan Airport:

| Code | Description |
| ---- | ----------- |
| `WT01` | Fog, ice fog, or freezing fog |
| `WT02` | Heavy fog or heavy freezing fog |
| `WT03` | Thunder |
| `WT04` | Ice pellets, sleet, snow pellets, or small hail |
| `WT05` | Hail |
| `WT06` | Glaze or rime |
| `WT08` | Smoke or haze |
| `WT09` | Blowing or drifting snow |

The primary land-based variables were snowfall and average air temperature.

