# How big are the asteroids that pass near Earth?

This Python script reads one week of NASA near-Earth object data and charts the estimated size of each asteroid.

## What I found

For 1 to 7 June 2026, the data lists 30 asteroids.

| Measure | Result |
| --- | --- |
| Average diameter | 0.207 km |
| Median diameter | 0.099 km |
| Smallest and largest | 0.007 km and 0.819 km |
| At least 100 m across | 15 of 30 |

The average is about twice the median because a few large asteroids pull it up.

## How it works

NASA gives a minimum and maximum estimated diameter for each asteroid. The script uses the midpoint, then draws a histogram and a pie chart and compares the average with Earth's diameter.

## Run it

```bash
pip install -r requirements.txt
python Asteroid_Radius_Categorization.py
```

## Limits

- One week and 30 asteroids is a small sample.
- The diameters are estimates, so the midpoint is an approximation.

## Data

NASA Near Earth Object Web Service, through [api.nasa.gov](https://api.nasa.gov/).
