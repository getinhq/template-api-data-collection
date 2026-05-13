import pytest
import responses
from fetch_data import get_weather

@responses.activate
def test_get_weather_success():
    responses.add(
        responses.GET,
        "https://api.mockweather.com/v1/current?city=London",
        json={"location": {"name": "London"}, "current": {"temp_c": 15.0, "humidity": 72}},
        status=200
    )
    
    result = get_weather("London")
    assert result is not None
    assert result.get("temperature") == 15.0
    assert result.get("humidity") == 72

@responses.activate
def test_get_weather_not_found():
    responses.add(
        responses.GET,
        "https://api.mockweather.com/v1/current?city=Atlantis",
        json={"error": "City not found"},
        status=404
    )
    
    result = get_weather("Atlantis")
    assert result is None
