# Collect Data from a Public API

## Objective
Use Python to fetch JSON data from an API and extract relevant fields.

## Task
1. Write a Python function `get_weather(city_name)` that fetches data from a simulated weather API.
2. The API endpoint is `https://api.mockweather.com/v1/current?city={city_name}`.
3. The API returns JSON like `{"location": {"name": "London"}, "current": {"temp_c": 15.0, "humidity": 72}}`.
4. Your function should extract the `temp_c` and `humidity` values and return them as a dictionary: `{"temperature": 15.0, "humidity": 72}`.
5. If the city is not found (status code 404), return `None`.

## Instructions
1. Implement your logic in `fetch_data.py` using the `requests` library.
2. The autograder will use the `responses` library to mock the API calls and test your function.
