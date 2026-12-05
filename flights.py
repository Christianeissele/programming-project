"""flights.py - find our flight in the OpenSky data and estimate the landing time.

Owner: Christian
Status: final version for D5.
"""

import math
import time
from datetime import timedelta

# positions of the fields in one OpenSky state vector
CALLSIGN = 1
LAST_CONTACT = 4
LON = 5
LAT = 6
ALTITUDE = 7
ON_GROUND = 8
VELOCITY = 9

MIN_SPEED_MS = 50  # slower than this: no useful estimate


def to_callsign(flight_number, airlines):
    """Turn a flight number like "LH 123" into a callsign like "DLH123"."""
    text = flight_number.replace(" ", "").upper()
    if len(text) > 3 and text[:3].isalpha() and text[:3] in airlines.values():
        return text
    code = text[:2]
    number = text[2:]
    if code not in airlines or not number.isdigit():
        return None
    return airlines[code] + number


def parse_state(vector):
    """Turn one state vector (list) into a dictionary with field names.
    Returns None if a field we need is missing or null."""
    try:
        callsign = vector[CALLSIGN]
        last_contact = vector[LAST_CONTACT]
        lon = vector[LON]
        lat = vector[LAT]
        altitude = vector[ALTITUDE]
        on_ground = vector[ON_GROUND]
        velocity = vector[VELOCITY]
    except (IndexError, TypeError):
        return None
    if callsign is None or lon is None or lat is None or on_ground is None:
        return None
    return {
        "callsign": callsign.strip(),
        "last_contact": last_contact,
        "lon": lon,
        "lat": lat,
        "altitude": altitude,
        "on_ground": on_ground,
        "velocity": velocity,
    }


def same_callsign(a, b):
    """Compare callsigns while ignoring leading zeros after the three-letter prefix."""
    return a[:3] == b[:3] and a[3:].lstrip("0") == b[3:].lstrip("0")


def find_flight(states, callsign):
    """Find our flight in the list of aircraft (dictionaries from parse_state).
    Returns the dictionary or None."""
    for aircraft in states:
        if not same_callsign(aircraft["callsign"], callsign):
            continue
        last_contact = aircraft["last_contact"]
        if last_contact is None or time.time() - last_contact > 60:
            continue
        return aircraft
    return None


def haversine_km(lat1, lon1, lat2, lon2):
    """Distance between two points on earth in km (haversine formula)."""
    r = 6371  # earth radius in km
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)
    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def estimate_landing(distance_km, speed_ms, now):
    """Estimated landing time without the approach buffer (main.py adds it).
    Returns None if the speed is missing or too low."""
    if speed_ms is None or speed_ms < MIN_SPEED_MS:
        return None
    seconds = distance_km * 1000 / speed_ms
    return now + timedelta(seconds=seconds)
