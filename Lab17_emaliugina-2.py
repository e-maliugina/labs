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

repo_dicts = response_dict['items']
repo_links, stars, hover_texts = [], [], []

for repo_dict in repo_dicts:
    repo_name = repo_dict['name']
    repo_url = repo_dict['html_url']
    repo_link = f"<a href='{repo_url}'>{repo_name}</a>"
    repo_links.append(repo_link)

    stars.append(repo_dict['stargazers_count'])

    owner = repo_dict['owner']['login']
    description = repo_dict['description']
    hover_text = f"{owner}<br />{description}"
    hover_texts.append(hover_text)

title = "Most-Starred Java Projects on GitHub"
labels = {'x': 'Repository', 'y': 'Stars'}

fig = ex.bar(
    x=repo_links, 
    y=stars, 
    title=title, 
    labels=labels,
    hover_name=hover_texts,
    color=stars,
    color_continuous_scale='Viridis'
)

fig.update_layout(
    title_font_size=28, 
    xaxis_title_font_size=20,
    yaxis_title_font_size=20
)

fig.write_html('java_repos.html')
