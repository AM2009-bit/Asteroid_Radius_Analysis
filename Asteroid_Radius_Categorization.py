import json
import pandas as pd
import matplotlib.pyplot as plt

# Open the file you saved
with open("asteroids.json", "r") as file:
    raw_data = json.load(file)

asteroid_sizes = []

# Loop through the dates and grab just the average diameter (in kilometers)
for date in raw_data["near_earth_objects"]:
    for asteroid in raw_data["near_earth_objects"][date]:
        min_size = asteroid["estimated_diameter"]["kilometers"]["estimated_diameter_min"]
        max_size = asteroid["estimated_diameter"]["kilometers"]["estimated_diameter_max"]

        # Calculate average diameter
        avg_size = (min_size + max_size) / 2
        asteroid_sizes.append(avg_size)

# Create a clean DataFrame
df = pd.DataFrame(asteroid_sizes, columns=["diameter_km"])
print(f"Loaded {len(df)} asteroids successfully!")

# Chart 1: The Histogram
df["diameter_km"].hist(bins=15, color="purple", edgecolor="black")
plt.title("Range of Asteroid Diameters")
plt.xlabel("Size in Kilometers")
plt.ylabel("Number of Asteroids")
plt.show()

# Chart 2: The Pie Chart
# Let's see how many are larger than 0.1 km (100 meters)
big_asteroids = len(df[df["diameter_km"] >= 0.1])
small_asteroids = len(df[df["diameter_km"] < 0.1])

plt.pie([big_asteroids, small_asteroids], labels=["Large (≥100m)", "Small (<100m)"], autopct="%1.1f%%")
plt.title("Asteroid Size Breakdown")
plt.show()

# Earth's diameter is 12,742 km
earth_diameter = 12742.0
average_asteroid_size = df["diameter_km"].mean()

# Find out how many times smaller the average asteroid is
times_smaller = earth_diameter / average_asteroid_size

print(f"The average asteroid size is {average_asteroid_size:.3f} km.")
print(f"On average, these asteroids are {times_smaller:,.0f} times smaller than Earth!")