import requests # this library is not available in codeHS
import sys

def get_weather(access_key, query):
    """Fetch weather data from Weatherstack API.
	https://weatherstack.com/ for singup and documentation
	"""
	
    api_url = (
        f"https://api.weatherstack.com/current"
        f"?access_key={access_key}"
        f"&query={query}"
    )

    response = requests.get(api_url)
    response.raise_for_status()  # Raises error for bad status codes (like 403)
    return response.json()

def weather_format(data):
    weather = data
    location = weather.get('location')
    current = weather.get('current')
    request = weather.get('request')

    # from request
    place = request.get('type')
    query = request.get('query')

    # from location
    time = location.get('localtime')
    country = location.get('country')
    region = location.get('region')

    # from current
    observed = current.get('observation_time')
    temp = current.get('temperature')
    feels_like = current.get('feelslike')
    wind_speed = current.get('wind_speed')
    wind_dir = current.get('wind_dir')
    code = current.get('weather_code')
    description = current.get('weather_descriptions')

    # formatted to mirror a news weather brodcast
    print("〰〰〰〰〰◄⇒⁜CURRENT WEATHER⁜⇐►〰〰〰〰〰")
    print(f"Type of place: {place}")
    print(f"Where:         {query}")
    print(f"Country:       {country}")
    print(f"Region:        {region}")
    print(f"Current Time:  {time}")
    print(f" ")
    print(f"Oberved at:    {observed}")
    print(f"Temperature:   {temp}°C")
    print(f"Feels like:    {feels_like}°C")
    print(f"Wind speed:    {wind_speed} kph")
    print(f"Wind Facing:   {wind_dir}")
    print(f" ")
    print(f"Weather Code:  {code}")
    print(f"Description:   {description}")
    print("----------〰〰〰◁⊫-▯-⫥▷〰〰〰----------")


    return data

def main():
    print(f"Python version: {sys.version}")
    
    # insert the name of the city you want to know the weather of
    CITY = input("What place's weather do you want to know? ")

    # use your own access key to activate the API
    ACCESS_KEY = "8d259279cffdc1b1aea90d676ec718cf"
    QUERY = CITY

    try:
        data = get_weather(ACCESS_KEY, QUERY)
        weather_format(data)
    except requests.exceptions.HTTPError as e:
        print(f"HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API. Check your internet connection.")
    except Exception as e:
        print(f"Error: {e}")


# Python starts the program here.
# It says: "If you're running THIS file (not importing it), then run main()."

if __name__ == "__main__":
    main()
'''
# further development ideas: AP CSP 2027
# - Add user input for airport codes and date
# - Handle pagination if there are many flights 

---

### `requirements.txt`
```'''
#requests==2.31.0
