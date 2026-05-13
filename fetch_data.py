import requests

def get_weather(city_name: str) -> dict | None:
    """
    Fetches weather data from the mock API and extracts temperature and humidity.
    
    Args:
        city_name: The name of the city.
        
    Returns:
        dict: Containing 'temperature' and 'humidity', or None if city not found.
    """
    url = f"https://api.mockweather.com/v1/current?city={city_name}"
    
    # TODO: Implement API fetch and data extraction
    return None

if __name__ == "__main__":
    print("Run pytest to test your logic!")
