import json
import os
import requests

url = os.getenv("FRUITS_API_URL", "https://jw4hjfzkg3.execute-api.us-east-1.amazonaws.com/v1").rstrip("/")
fruit = {"name": "Grapes", "color": "Green", "flavor": "Sour"}
print("POST /fruit", json.dumps(fruit))
response = requests.post(f"{url}/fruit", json=fruit, timeout=15)
print(response.status_code, response.text)
response.raise_for_status()
if response.text.strip() and response.json() != {}:
    raise ValueError("Unexpected PutItem response")
response = requests.get(f"{url}/fruit/Grapes", params={"color": "Green"}, timeout=15)
print("GET", response.url, response.status_code)
print(json.dumps(response.json(), indent=2))
response.raise_for_status()
if response.json().get("Item", {}).get("Flavor", {}).get("S") != "Sour":
    raise ValueError("Could not verify green grapes")
