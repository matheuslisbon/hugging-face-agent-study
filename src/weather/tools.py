from datetime import datetime
import requests
from zoneinfo import ZoneInfo
from smolagents import tool



@tool
def get_fuso(location: str) -> dict:
    """
    Get the current time zone offset for a given location in hours

    Args:
        location: The name of the location (e.g., "America/Sao_Paulo").

    Returns:
        A dictionary containing the location and its time zone offset in hours.

    """
    # Implement your weather fetching logic here


    return {
        "location": location,
        "offset": datetime.now(ZoneInfo(location)).utcoffset().total_seconds() / 3600  # Example offset in hours
    }

@tool
def search_location(location: str) -> dict:
  """
  Search for a city and return its name, state, country, and time zone.

  Args:
      location: Only the name of the city, without state or country. Ex: "Recife".

  Returns:
      A dictionary with the found location options.
  """
  resposta = requests.get(
      "https://geocoding-api.open-meteo.com/v1/search",
      params={"name": location, "count": 5, "language": "en"},
      timeout=10,
  )
  resposta.raise_for_status()
  resultados = resposta.json().get("results")
  if not resultados:
      raise ValueError(f"City not found: {location}")
  return {
      "options": [
          {
              "name": r["name"],
              "state": r.get("admin1"),
              "country": r.get("country"),
              "timezone": r.get("timezone"),
          }
          for r in resultados
      ]
  }

@tool
def get_my_location() -> dict:
    """
    Estimates the city and time zone from which the code is running based on the IP.

    Returns:
        A dictionary with the estimated city, state, country, and time zone.
    """
    resposta = requests.get("https://ipapi.co/json/", timeout=10)
    resposta.raise_for_status()
    d = resposta.json()
    return {
        "city": d.get("city"),
        "state": d.get("region"),
        "country": d.get("country_name"),
        "timezone": d.get("timezone"),
    }
