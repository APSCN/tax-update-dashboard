import json
from datetime import date

with open("data.json","r") as f:
    data = json.load(f)

data["lastRefresh"] = str(date.today())

with open("data.json","w") as f:
    json.dump(data,f,indent=2)
    