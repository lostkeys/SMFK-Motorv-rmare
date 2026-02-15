import requests
import json
from datetime import datetime, timedelta

# Define the API endpoint
API_URL = "https://api.myweblog.se/api_v2.php"

# Define the headers
headers = {
    "qType": "getBookings",
    "userName": "77-fredan",
    "authToken": "mwla1_ljfuoWo2OUMPZY3f8KZ1xCvgI4fcccTxv91T6qVUkIJjGNzPyyQ6blnTpC5BOZ8j4228007807"
}

# Calculate date range
from_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
to_date = (datetime.now() + timedelta(days=7)).strftime("%Y-%m-%d")

# Define the request payload
payload = {
    "aircraftID": "YOUR_AIRCRAFT_ID_HERE__OPTIONAL",
    "from_date": from_date,
    "to_date": to_date
}

try:
    # Send the POST request
    response = requests.post(API_URL, headers=headers, data=payload, verify=True)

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
