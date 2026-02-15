import json
import requests
from datetime import datetime, timedelta

def has_booking_in_next_two_hours(json_file):
    """Check if there is a booking within the next two hours."""
    # Load JSON data
    with open(json_file, 'r') as file:
        data = json.load(file)

    # Get current time
    now = datetime.now()
    two_hours_later = now + timedelta(hours=2)

    # Loop through active bookings
    for booking in data.get("getBookingsResult", {}).get("activeBookings", []):
        try:
            b_start = datetime.strptime(booking["bStart"], "%Y-%m-%d %H:%M:%S")
            if now <= b_start <= two_hours_later:
                return True  # A booking starts within the next two hours
        except ValueError:
            print(f"Invalid date format for booking: {booking['bStart']}")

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
