# Simple Weather Prediction Program

def predict_weather(humidity, wind_speed, pressure):
    if humidity > 80 and pressure < 1005:
        return "Rainy / Stormy"
    elif humidity > 60 and wind_speed > 15:
        return "Cloudy / Windy"
    elif humidity < 50 and pressure > 1015:
        return "Sunny / Clear"
    else:
        return "Partly Cloudy / Normal"

print("--- Weather Prediction ---")
humidity = float(input("Enter Humidity (%): "))
wind_speed = float(input("Enter Wind Speed (km/h): "))
pressure = float(input("Enter Pressure (hPa): "))

result = predict_weather(humidity, wind_speed, pressure)
print(f"\nPredicted Weather: {result}")
