# Boston Winter Climate Analysis

This project was completed for my Intro to Data Analytics course. I looked at winter weather patterns in Boston from 2015–2024, focusing on changes in snowfall and how they relate to air and ocean temperatures.

The data comes from NOAA, using weather observations from Boston Logan International Airport and ocean data from buoy 44013. I used Python to clean, combine, and summarize the datasets, then used Power BI to explore the data and create visualizations.

## Tools

- Python
- Pandas
- NumPy
- Power BI

## Analysis

The project focused on a few main questions:

- Has snowfall in Boston decreased over the last ten years?
- How does average winter air temperature relate to snowfall?
- Is there a relationship between nearby ocean temperatures and snowfall?
- How have the number of snowy days changed over time?

Overall, the data showed lower snowfall totals and fewer snowy days in more recent years. Warmer air temperatures had a noticeable relationship with lower snowfall, while the relationship between ocean temperature and snowfall was weaker.

## Visualizations

### Snowfall by Year

![Total winter snowfall by year](visualizations/snowfall-by-year.png)

### Air Temperature and Snowfall

![Average air temperature vs snowfall](visualizations/air-temp-vs-snowfall.png)

### Ocean Temperature and Snowfall

![Average ocean temperature vs snowfall](visualizations/oceantemp-vs-snow.png)

## Repository

- `analysis/` - Python analysis and Power BI dashboard
- `visualizations/` - Charts and tables from the analysis
- `data/` - Data used for the project and variable information
- `report/` - Final written report

## Data Source

Weather and ocean data were obtained from the National Oceanic and Atmospheric Administration (NOAA).

