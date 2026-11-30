import os
from dotenv import load_dotenv
import requests 
#Load the variables from .env to here
load_dotenv()
#Load the steam API Key
api_key = os.getenv("STEAM_API_KEY")
print(api_key[:4])
#Create a dictionary with all the parameters for the URL
api_params = {'appid':'730','key':api_key,'steamid':'76561199520515362'}
r = requests.get('https://api.steampowered.com/ISteamUserStats/GetUserStatsForGame/v2/', params=api_params)
print(r.status_code)
data = r.json()
#Takes out only the stats from the provided data
stats = data['playerstats']['stats']
#Looks through the stats list to match all the if statements with their values, kills, deaths, damage and etc.
for stat in stats:
	if stat['name'] == 'total_kills':
		kills = stat['value']
		print(kills)
	if stat['name'] == 'total_deaths':
		deaths = stat['value']
		print(deaths)
	if stat['name'] == 'total_damage_done':
		damage = stat['value']
		print(damage)
	if stat['name'] == 'total_rounds_played':
		rounds = stat['value']
		print(rounds)
	if stat['name'] == 'total_matches_won':
		wins = stat['value']
		print(wins)
	if stat['name'] == 'total_matches_played':
		matches = stat['value']
		print(matches)
	if stat['name'] == 'total_mvps':
		mvps = stat['value']
		print(mvps)
