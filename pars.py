import json

with open('unused.json', 'r') as f:
    data = json.load(f)
for i in data:
    print(i['error']['message'].split("'")[1], end=' ')