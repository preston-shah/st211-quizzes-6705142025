from unittest.mock import patch
from weather_ps import describe_weather

@patch("weather_ps.get_temperature")
def test_pleasant_weather(mock_temp):
    mock_temp.return_value = 20
    assert describe_weather() == "Pleasant"

@patch("weather_ps.get_temperature")
def test_cold_weather(mock_temp):
    mock_temp.return_value = 5
    assert describe_weather() == "Cold"