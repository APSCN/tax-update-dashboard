import json
import requests
from datetime import datetime

with open("data.json", "r") as file:
    data = json.load(file)

for source in data["sources"]:

    try:

        response = requests.get(
            source["url"],
            timeout=20
        )

        source["notes"] = (
            f"Website reachable (HTTP {response.status_code})"
        )

        source["lastChecked"] = (
            datetime.now().strftime("%Y-%m-%d %H:%M")
        )

    except Exception as e:

        source["status"] = "Review"

        source["notes"] = str(e)

data["lastRefresh"] = datetime.now().strftime(
    "%Y-%m-%d %H:%M"
)

with open("data.json", "w") as file:
    json.dump(data, file, indent=2)

print("Monitoring check completed.")
