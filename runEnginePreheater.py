import json
import requests
from datetime import datetime, timedelta

def has_booking_in_next_two_hours(json_file):
    """Check if there is a booking within the next two hours."""
    # Load JSON data
    with open(json_file, 'r') as file:
        data = json.load(file)

    # Use timezone-aware datetimes to match v4 ISO timestamps
    now = datetime.now().astimezone()
    two_hours_later = now + timedelta(hours=2)

    # Loop through v4 bookings
    for booking in data.get("bookings", []):
        try:
            # v4 structure: bookings[].times.start_local (ISO 8601 with offset)
            start_local = booking["times"]["start_local"]
            b_start = datetime.fromisoformat(start_local)
            if b_start.tzinfo is None:
                b_start = b_start.replace(tzinfo=now.tzinfo)

            if now <= b_start <= two_hours_later:
                return True  # A booking starts within the next two hours
        except (KeyError, TypeError, ValueError):
            print(f"Invalid booking data: {booking}")

    return False  # No bookings in the next two hours

def turn_on_shelly():
    """Send an HTTP request to turn on the Shelly Plug."""
    shelly_url = "http://192.168.8.102/relay/0?turn=on"
    try:
        response = requests.get(shelly_url, timeout=5)
        if response.status_code == 200:
            print("Shelly Plug turned ON successfully.")
        else:
            print(f"Failed to turn on Shelly Plug. HTTP Status: {response.status_code}")
    except requests.RequestException as e:
        print(f"Error connecting to Shelly Plug: {e}")

# Example usage
json_file = "bookings.json"
if has_booking_in_next_two_hours(json_file):
    print("There is a booking in the next two hours. Turning on Shelly Plug...")
    turn_on_shelly()
else:
    print("No bookings in the next two hours.")
