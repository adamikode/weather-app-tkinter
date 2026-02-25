import tkinter as tk
import requests

# Weather codes mapped to text, emoji, and background color
weather_codes = {
    0: ("Clear sky", "☀️", "#FFD700"),
    1: ("Mostly sunny", "🌤️", "#FFE680"),
    2: ("Partly cloudy", "☁️", "#C0C0C0"),
    3: ("Overcast", "🌥️", "#A0A0A0"),
    45: ("Fog", "🌫️", "#B0B0B0"),
    48: ("Fog + Depositing rime", "🌫️", "#B0B0B0"),
    51: ("Drizzle (light)", "🌦️", "#87CEEB"),
    61: ("Rain (light)", "🌧️", "#00BFFF"),
    63: ("Rain (moderate)", "🌧️", "#1E90FF"),
    80: ("Showers (heavy)", "⛈️", "#1E90FF"),
    95: ("Thunderstorm", "🌩️", "#4B0082")
}

def geocode_city(city_name):
    """Return latitude and longitude for a city using OpenStreetMap Nominatim"""
    url = "https://nominatim.openstreetmap.org/search"
    params = {"q": city_name, "format": "json"}
    response = requests.get(url, params=params, headers={"User-Agent": "Python Tkinter app"})
    data = response.json()
    if len(data) == 0:
        return None
    latitude = float(data[0]["lat"])
    longitude = float(data[0]["lon"])
    return latitude, longitude

def get_weather():
    city = city_entry.get()
    coords = geocode_city(city)
    if coords is None:
        result_label.config(text="City not found!", bg="white")
        return

    latitude, longitude = coords
    url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true"
    response = requests.get(url)
    data = response.json()

    temperature = data["current_weather"]["temperature"]
    weather_code = data["current_weather"]["weathercode"]
    weather_text, emoji, color = weather_codes.get(weather_code, ("Unknown", "❓", "white"))

    result_label.config(
        text=f"{emoji} {city}\nTemperature: {temperature}°C\nWeather: {weather_text}",
        bg=color
    )

# Tkinter window
root = tk.Tk()
root.title("Weather App")
root.geometry("350x200")

# City input
city_entry = tk.Entry(root, width=25, font=("Arial", 14))
city_entry.pack(pady=10)
city_entry.insert(0, "Budapest")  # default value

# Fetch button
fetch_button = tk.Button(root, text="Get Weather", command=get_weather, font=("Arial", 12))
fetch_button.pack(pady=10)

# Result label
result_label = tk.Label(root, text="", font=("Arial", 14), width=30, height=4)
result_label.pack(pady=10)

root.mainloop()
