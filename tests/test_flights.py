"""Assert tests for flights.py. No API is called.
Run from the project folder with: python3 -m tests.test_flights
"""
import time
from datetime import datetime
from flights import to_callsign, parse_state, find_flight, haversine_km, estimate_landing
from main import AIRLINES

now = int(time.time())
vector = ["3c6444", "DLH098  ", "Germany", now, now, 8.56, 53.74, 9800.0, False, 238.0]
old_vector = ["a1b2c3", "DLH1  ", "Germany", now - 500, now - 500, 8.0, 50.0, 9000.0, False, 230.0]

# to_callsign: normal flight number, unknown airline, callsign typed in directly
assert to_callsign("LH 123", AIRLINES) == "DLH123"
assert to_callsign("XY 123", AIRLINES) is None
assert to_callsign("dlh4ab", AIRLINES) == "DLH4AB"

# parse_state: valid vector, vector with missing values
assert parse_state(vector)["callsign"] == "DLH098"
assert parse_state(["x", None, "DE", now, now, None, None, None, False, None]) is None
assert parse_state(["x", "DLH123"]) is None

# find_flight: leading zero, not found, old position skipped
states = [parse_state(vector)]
assert find_flight(states, "DLH98")["callsign"] == "DLH098"
assert find_flight(states, "UAL1") is None
assert find_flight([parse_state(old_vector)], "DLH1") is None
no_contact_vector = ["a1b2c3", "DLH1  ", "Germany", now, None, 8.0, 50.0, 9000.0, False, 230.0]
assert find_flight([parse_state(no_contact_vector)], "DLH1") is None

# haversine_km: Frankfurt to Munich is about 300 km
assert 290 < haversine_km(50.0379, 8.5622, 48.3538, 11.7861) < 320

# estimate_landing: no speed, normal case (412 km at 238 m/s is about 29 minutes)
start = datetime(2026, 12, 5, 12, 0)
assert estimate_landing(412, None, start) is None
assert estimate_landing(412, 238, start).strftime("%H:%M") == "12:28"

print("All flights.py tests passed.")
