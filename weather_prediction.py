# Simple Flood and Cyclone Prediction System
# No APIs, CSV files, or complicated code required

def predict_flood(rainfall_mm, river_level_m, soil_moisture_percent):
    """
    Predict flood risk based on rainfall, river level, and soil moisture
    """
    risk_score = 0

    
    # Rainfall assessment (mm per day)
    if rainfall_mm >20:
        risk_score += 90
    elif rainfall_mm > 10:
        risk_score += 65
    elif rainfall_mm > 5:
        risk_score += 10
    
    # River level assessment (meters)
    if river_level_m > 3:
        risk_score += 10
    elif river_level_m >1.5:
        risk_score += 20
    elif river_level_m <0.5:
        risk_score += 70
    
    # Soil moisture assessment (percentage)
    if soil_moisture_percent > 80:
        risk_score += 25
    elif soil_moisture_percent > 60:    
        risk_score += 15
    elif soil_moisture_percent > 40:
        risk_score += 5
    
    return risk_score

def predict_cyclone(wind_speed_kmh, pressure_mb, temperature_c, humidity_percent):
    """
    Predict cyclone risk based on wind speed, pressure, temperature, and humidity
    """
    risk_score = 0
    
    # Wind speed assessment (km/h)
    if wind_speed_kmh > 120:
        risk_score += 40
    elif wind_speed_kmh > 80:
        risk_score += 30
    elif wind_speed_kmh > 50:
        risk_score += 15
    
    # Atmospheric pressure assessment (millibars)
    if pressure_mb < 950:
        risk_score += 40
    elif pressure_mb < 980:
        risk_score += 25
    elif pressure_mb < 1000:
        risk_score += 10
    
    # Temperature assessment (Celsius)
    if temperature_c > 30:
        risk_score += 10
    elif temperature_c > 26:
        risk_score += 5
    
    # Humidity assessment (percentage)
    if humidity_percent > 80:
        risk_score += 10
    elif humidity_percent > 60:
        risk_score += 5
    
    return risk_score

def get_risk_level(score):
    """
    Convert risk score to risk level
    """
    if score >= 70:
        return "EXTREME", "Immediate evacuation recommended!"
    elif score >= 50:
        return "HIGH", "Prepare for evacuation and monitor closely"
    elif score >= 30:
        return "MODERATE", "Stay alert and follow weather updates"
    elif score >= 15:
        return "LOW", "Normal precautions advised"
    else:
        return "MINIMAL", "No immediate threat"

def main():
    print("=" * 60)
    print("FLOOD AND CYCLONE PREDICTION SYSTEM IN SUNDARBAN DELTA!")
    print("=" * 60)
    print()
    
    # Get user choice
    print("Select prediction type:")
    print("1. Flood Prediction")
    print("2. Cyclone Prediction")
    print("3. Both")
    
    choice = input("\nEnter your choice (1/2/3): ")
    print()
    
    if choice in ['1', '3']:
        print("-" * 60)
        print("FLOOD PREDICTION")
        print("-" * 60)
        
        try:
            rainfall = float(input("Enter rainfall (mm per day): "))
            river_level = float(input("Enter river level (meters): "))
            soil_moisture = float(input("Enter soil moisture (%): "))
            
            flood_score = predict_flood(rainfall, river_level, soil_moisture)
            level, message = get_risk_level(flood_score)
            
            print(f"\n>>> FLOOD RISK: {level} (Score: {flood_score}/100)")
            print(f">>> {message}")
            print()
            
        except ValueError:
            print("Error: Please enter valid numbers!")
            return
    
    if choice in ['2', '3']:
        print("-" * 60)
        print("CYCLONE PREDICTION")
        print("-" * 60)
        
        try:
            wind_speed = float(input("Enter wind speed (km/h): "))
            pressure = float(input("Enter atmospheric pressure (mb): "))
            temperature = float(input("Enter temperature (°C): "))
            humidity = float(input("Enter humidity (%): "))
            
            cyclone_score = predict_cyclone(wind_speed, pressure, temperature, humidity)
            level, message = get_risk_level(cyclone_score)
            
            print(f"\n>>> CYCLONE RISK: {level} (Score: {cyclone_score}/100)")
            print(f">>> {message}")
            print()
            
        except ValueError:
            print("Error: Please enter valid numbers!")
            return
    
    print("=" * 60)
    print("Stay safe and follow official weather warnings!")
    print("=" * 60)

if __name__ == "__main__":
    main()
