import requests 
import json 


city_input = input('Write name of the city\n')
geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city_input}&count=1&format=json"
city_response = requests.get(geo_url)
city_data = city_response.json()


if 'results' not in city_data or len(city_data['results']) == 0:
	print("Oops! That City doesn't exist. Please check your spelling.")
else: 
	lat = city_data['results'][0]['latitude']
	lon = city_data['results'][0]['longitude']

	url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m"
	response = requests.get(url)
	weather_data = response.json()


	temp = weather_data['current']['temperature_2m']
	wind = weather_data['current']['wind_speed_10m']

	print(f"Current temperature in {city_data['results'][0]['name']}: {temp}°C")
	if temp > 35: 
		print('Scorching outside, stay hydrated')
	else: 
		print('A Good Day to go outside')
	print(f'Wind Speed: {wind}km/h')
	if wind > 20: 
		print('its quite dusky or windy outside')
	else: 
		print('The wind is calm and pleasant')