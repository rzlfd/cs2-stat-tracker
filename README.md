# cs2-stat-tracker
Statistics tracker for CS2 using the Steam Web API

A statistic tracker for FPS games, Counter Strike 2 in Particular. I want to build something that can help me understand my statistics by looking at all games played on my account, and calculating averages like my K/D, Average damage per round,  Average Assists and MVPs.

MVP
- Take a Steam ID
- Fetch CS2 stats from the Steam Web API
- Calculate K/D, average damage per round, MVPs
- Print the result
  
Diagram
![System diagram](docs/system-diagram.png)

Plans
- Set up the repo and environment
- Test the API key manually
- Fetch CS2 Data
- Calculate the Averages
- Make an interface
- Add JSON caching
- Document all the steps above while doing them

## Milestone 2: Testing the API

- Tested the API key with my steamID64 and the game ID manually to calculate data beforehand to compare to later
- Identified which data is useful to me and the final calculations
- Dropped the idea of Average Assists per Game since there is no data about assists
- The final 4 stats I decided on are Kill to Death Ratio, Average Damage per Round, Win rate and MVP rate

| Stat | Formula | Expected result |
| --- | --- | --- |
| Kill to Death Ratio | total_kills ÷ total_deaths | 1.22 |
| Average Damage per Round | total_damage_done ÷ total_rounds_played | 152.02 |
| Win rate | total_matches_won ÷ total_matches_played × 100 | 47.50% |
| MVP rate | total_mvps ÷ total_rounds_played × 100 | 17.31% |

**Limitation:** The Steam API provides me with only lifetime totals across all game modes, so the statistics sometimes may appear inflated or inaccurate.

## Milestone 3: Fetching CS2 Data

1. Created a `.env` file that stores the API key, so it is never written in the code or uploaded to GitHub
2. Used `python-dotenv` to load the key into the main Python file (`src/cs2_tracker.py`)
3. Sent a request to the Steam Web API with `requests` and isolated the stats from the rest of the data
4. Created a loop that looks through the stats and uses `if` statements to find each value needed
5. Stored each value in its own named variable (kills, deaths, damage, rounds, wins, matches, MVPs)

## Milestone 4: Calculating the Averages

1. Calculated K/D, average damage per round, win rate and MVP rate from the stored values
2. Added detailed comments so the game statistics are clear to anyone reading the code
3. Checked the results against the expected values from Milestone 2, and all 4 match

## Milestone 5: Interface

1. Added the ability to input your own SteamID64, using `input()`
2. The data is fetched from the Steam Web API with the API key and output in an understandable way

## Milestone 6: JSON Caching

1. If the data isn't in the cache yet, it is fetched from Steam and stored in `cache.json`
2. Next time, the data is loaded from the cache instead
3. Caching improves efficiency by not having to request data from Steam every time for the same request
