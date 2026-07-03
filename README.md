# 🌦️ Python PyQt5 Weather App

A beautiful, sleek desktop weather application built using Python, **PyQt5**, and the **OpenWeatherMap API**. This app fetches real-time global weather conditions and displays them cleanly with dynamic sizing, temperatures in both Celsius and Fahrenheit, and custom weather condition emojis.

---

## ✨ Features

* **Real-Time Data:** Connects directly to the OpenWeatherMap API for live data.
* **Dual Temperature Display:** Automatically converts and displays temperatures in both Celsius (°C) and Fahrenheit (°F).
* **Dynamic Emojis:** Displays large weather art (e.g., ⛈️, 🌧️, ❄️, ☀️) corresponding to the exact current weather ID condition code.
* **Robust Error Handling:** Smoothly handles user typos ("City Not Found"), missing internet connections, and expired API keys without crashing.
* **Modern CSS Styling:** Utilizes PyQt Stylesheets for large, centered, readable text and sleek typography.

---

## 🛠️ Prerequisites & Installation

Before running this application, make sure you have Python installed on your computer. You will also need to install two external libraries: `requests` and `PyQt5`.

### 1. Install the dependencies
Open your terminal or command prompt and run:

```bash
pip install PyQt5 requests
--- 

### 2. Get a Free API Key
To fetch live data, this app utilizes OpenWeatherMap.

1.Go to OpenWeatherMap and create a free account.

2.Generate an API Key (also called an appid).

3.Open the code, locate the getWeather method, and replace the placeholder key with your unique token:
api_key = "YOUR_API_KEY_HERE"