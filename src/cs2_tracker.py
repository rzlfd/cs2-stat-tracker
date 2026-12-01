import json
import os
from dotenv import load_dotenv
import requests 
#Load the variables from .env to here
load_dotenv()
#Load the steam API Key
api_key = os.getenv("STEAM_API_KEY")
#Ask the steam ID from the User
steamID = int(input('Enter your SteamID64 -> '))
#Create a dictionary with all the parameters for the URL
api_params = {'appid':'730','key':api_key,'steamid':steamID}
#Check if the cache file already exists, if it does read from its contents and store it in data, if not open the cache file in write mode and store the data from data in it.
if os.path.exists('cache.json'):
	with open("cache.json","r") as f:
		data = json.load(f)
else:
	with open("cache.json","w") as f:
		r = requests.get('https://api.steampowered.com/ISteamUserStats/GetUserStatsForGame/v2/', params=api_params)
		data = r.json()
		json.dump(data, f)
#Takes out only the stats from the provided data
stats = data['playerstats']['stats']
#Looks through the stats list to match all the if statements with their values, kills, deaths, damage and etc.
for stat in stats:
	if stat['name'] == 'total_kills':
		kills = stat['value']
	if stat['name'] == 'total_deaths':
		deaths = stat['value']
	if stat['name'] == 'total_damage_done':
		damage = stat['value']
	if stat['name'] == 'total_rounds_played':
		rounds = stat['value']
	if stat['name'] == 'total_matches_won':
		wins = stat['value']
	if stat['name'] == 'total_matches_played':
		matches = stat['value']
	if stat['name'] == 'total_mvps':
		mvps = stat['value']
#Calculate all the statistics, Hint if you dont know how these stats are calculated: K/D is Kills/Deaths the higher the better, ADR  -> Average Damager per Round  is calculated by Total Damage/Number of Rounds, Win Rate -> Total_wins/total matches, MVP rate ->  number of MVP rounds/total rounds.
KD = round(kills/deaths,2)
ADR = damage//rounds
WR = round(wins/matches,2)*100
MVPR = round(mvps/rounds,4)*100
print(f"K/D - {KD}\nADR - {ADR}\nWin Rate - {WR}%\nMVP Rate - {MVPR}%")
