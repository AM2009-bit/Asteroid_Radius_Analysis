# Asteroid-Analysis
Here, I analyzed a public dataset to produce graphs pertaining to a valid conclusion. This is a trial for further projects in detail. 
# ExoSize-Analysis: Exoplanet & Asteroid Dimensional Scaling

A data science project that explores the physical dimensions of cosmic bodies. This project parses interstellar data to find the range of celestial diameters, creates targeted visual segmentations via histograms and pie charts, and statistically compares discovered planetary bodies against Earth's baseline dimensions.

## 🚀 Project Overview

The objective of this project is to analyze the distribution of exoplanetary sizes discovered across the universe and contextualize them against familiar solar system baselines. 

### Key Features
* **Data Ingestion:** Collects and refines planet radius datasets from the NASA Exoplanet Archive.
* **Distribution Modeling:** Maps the wide range of planet diameters using dynamic histograms.
* **Target Range Segmentation:** Isolates specific size cohorts (e.g., "Earth-like" or "Super-Earths") via fractional pie charts.
* **Baseline Benchmarking:** Computes the mean percentage variance to show whether discovered bodies are statistically larger or smaller than Earth.

---

## 📊 Visualizations & Data Analysis

### 1. Diameter Distribution (Histogram)
The script calculates the true diameter from raw radius data and plots its frequency. This highlights the distribution patterns between small rocky worlds, gaseous sub-Neptunes, and massive Jovian gas giants.

### 2. Cohort Fractional Shares (Pie Chart)
Using customizable boundaries, the dataset is segmented to find the precise percentage of discovered worlds that fit a chosen window (e.g., Earth-sized variants between `1.0` and `3.0` Earth diameters).

### 3. Comparison Metrics
Returns programmatic outputs determining the baseline differences from Earth:
> *"The mean exoplanet radius is X.XX Earth radii. On average, discovered celestial bodies are XX.X% LARGER than Earth."*

---

## 🛠️ Tech Stack & Dependencies

* **Language:** Python 3.10+
* **Data Frameworks:** `pandas`, `numpy`
* **Visualization Engines:** `matplotlib`, `seaborn`

To install the required environment packages locally, run:
```bash
pip install -r requirements.txt
