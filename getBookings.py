import requests
import json
from datetime import datetime, timedelta

# Main API v4 endpoint
API_URL = "https://api.myweblog.se/main/v4/bookings/"
AUTH_TOKEN = "mwla1_krEDFd2U0WYmlps6kzSIK9KbAcIkH7m2y1GdeI8fE6C0w46REZzp9kAKxi4eprhY2007438544"
OBJECT_ID = None  # Example: 529. Keep as None to fetch all objects.

# Define the headers according to v4 docs
headers = {
    "Authorization": f"Bearer {AUTH_TOKEN}",
    "Content-Type": "application/json",
}

# Calculate date range
from_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
to_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")

# Define the request query parameters according to v4 docs
params = {
    "date_from": from_date,
    "date_to": to_date,
}
if OBJECT_ID is not None:
    params["object_id"] = OBJECT_ID

try:
    # Send the GET request
    response = requests.get(API_URL, headers=headers, params=params, timeout=30, verify=True)

    # Check if the request was successful
    if response.status_code == 200:
        # Save the JSON response to a file
        with open("bookings.json", "w") as file:
            json.dump(response.json(), file, indent=4)

        print("Data successfully saved to bookings.json")
    else:
        print(f"Error: Received status code {response.status_code}")
        print("Response:", response.text)
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
