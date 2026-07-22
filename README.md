# Live Weather Analytics Dashboard

## Overview

This Python project retrieves real-time weather information using the OpenWeatherMap API and presents the data in both textual and graphical formats.

---

## Features

- Real-time Weather Data
- Temperature
- Feels Like Temperature
- Humidity
- Atmospheric Pressure
- Wind Speed
- Visibility
- Error Handling
- Data Visualization using Matplotlib

---

## Technologies Used

- Python
- Requests
- Matplotlib
- OpenWeatherMap API

---

## Installation

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Edit `config.py`

```python
API_KEY = "YOUR_API_KEY"
CITY_NAME = "Delhi"
UNIT = "metric"
```

Generate API Key from:

https://openweathermap.org/api

---

## Run Project

```bash
python main.py
```

---

## Sample Output

```
========== LIVE WEATHER REPORT ==========

City           : Delhi
Country        : IN
Weather        : Clouds
Description    : Overcast Clouds
Temperature    : 31.4 °C
Feels Like     : 36.1 °C
Humidity       : 70 %
Pressure       : 1002 hPa
Wind Speed     : 5.8 m/s
Visibility     : 6 km

=========================================
```

A bar graph will also appear showing:

- Temperature
- Humidity
- Pressure
- Wind Speed

---

## Learning Outcomes

- REST API Integration
- JSON Data Parsing
- Exception Handling
- Python Functions
- Data Visualization
- Clean Project Structure
