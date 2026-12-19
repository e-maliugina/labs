"""Program Name: Lab17-emaliugina-2.py
   Author: Elizaveta Maliugina
   Purpose: Modifies python_repos_visual.py to analyze and visualize the top repositories for another language
   Starter Code: python_repos_visual.py
   Date: 12/18/2026"""

import requests
import plotly.express as ex

base_url = "https://api." + "github.com"
endpoint = "/search/repositories"
url = base_url + endpoint + "?q=language:java+sort:stars+stars:>10000"

headers = {"Accept": "application/vnd.github.v3+json"}
r = requests.get(url, headers=headers)
print(f"Status code: {r.status_code}")

response_dict = r.json()
print(f"Complete results: {not response_dict['incomplete_results']}")