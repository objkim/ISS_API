import requests

url_iss="http://api.open-notify.org/iss-now.json"
response_iss = requests.get(url=url_iss)
data_iss = response_iss.json()
data_lat = data_iss["iss_position"]["latitude"]
data_long = data_iss["iss_position"]["longitude"]

url_s_s = "https://api.sunrise-sunset.org/json"
parameters = {
    "lat": data_lat,
    "lng": data_long,
    "formatted": 0,
}
response_s_s = requests.get(url=url_s_s, params=parameters)
data_s_s = response_s_s.json()
sunrise = data_s_s["results"]["sunrise"]
sunset = data_s_s["results"]["sunset"]
print(f"Sunrise: {sunrise}\nSunset: {sunset}")
