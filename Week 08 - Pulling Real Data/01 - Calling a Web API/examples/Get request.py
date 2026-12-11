#1
import requests

response = requests.get("https://api.github.com/orgs/python")
print(response.status_code)

#2
print(requests.get("https://api.github.com/orgs/python").status_code)             # 200
print(requests.get("https://api.github.com/this-does-not-exist-xyz").status_code) # 404

#3
import json

text = '{"name": "Rex", "age": 4, "vaccinated": true, "owner": null, "tags": ["dog", "friendly"]}'
print(type(text))                    # just text

pet = json.loads(text)               # this is what response.json() does for you
print(type(pet))                     # a dictionary
print(pet["name"], pet["vaccinated"], pet["owner"], pet["tags"][0])

#5
data = requests.get("https://api.github.com/orgs/python").json()

# data["repo_count"] would raise KeyError - that field does not exist.
# .get() returns a fallback instead of crashing:
repo_count = data.get("repo_count", "unknown")
print(repo_count)

# safe to use the same way even on a field that does exist:
print(data.get("public_repos", "unknown"))

#6
import requests

url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
response = requests.get(url, timeout=10)
print(response.status_code)
print(response.text[:100])

#7
import pandas as pd

records = [
    {"id": "a1", "properties": {"mag": 4.5, "place": "Chile", "time": 1700000000000}},
    {"id": "a2", "properties": {"mag": None, "place": "Japan", "time": 1700003600000}},
    {"id": "a3", "properties": {"mag": 5.1, "place": "Peru", "time": 1700007200000}},
]

df = pd.json_normalize(records)
print(df.columns.tolist())
df

#8
quakes = pd.DataFrame({"place": ["Chile", "Japan"], "coordinates": [[-70.1, -33.4, 12.0], [139.7, 35.7, 30.5]]})
quakes["depth_km"] = quakes["coordinates"].apply(lambda coords: coords[2])
quakes
