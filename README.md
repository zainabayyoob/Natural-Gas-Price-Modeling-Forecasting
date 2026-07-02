# Natural Gas Price Modeling & Forecasting

## 📌 Project Overview
This project delivers a data-driven prototype to analyze, interpolate, and extrapolate natural gas prices for long-term commodity storage contracts. By taking a historical monthly price snapshot, the engine builds a continuous pricing curve capable of evaluating market prices at any date in the past, alongside a 1-year forward-looking forecast.

## 🧮 Mathematical Framework
Instead of simple linear progression, this model utilizes **Harmonic Regression via Ordinary Least Squares (OLS)**. The timeline is projected into a Fourier transformation space using sine and cosine frequencies mapped to a 1-year orbital cycle:
* **Long-Term Drift:** Captures structural macroeconomic asset appreciation over time.
* **Harmonic Seasonality:** Mathematically models winter heating spikes (high demand) and summer shoulder troughs (storage injection periods).

## 🚀 Key Features
* **Continuous Interpolation:** Input any historical date to receive a calculated fair market value.
* **1-Year Extrapolation:** Projects pricing trends smoothly into the future to guide structural trading desk decisions.
* **Automated Data Visualization:** Generates a high-resolution chart matching the calibration curve against historical inputs.

## 🛠️ Technology Stack
* Python 3
* Scikit-Learn (LinearRegression)
* Pandas & NumPy (Time-Series Alignment)
* Matplotlib (Visualization & Plotting)