# api_client.py
# my part of the project (Ihsan)
# this file gets the data from the internet
# fetch_json is from the starter code of the project brief

import json
import urllib.error
import urllib.request


BASE_URL = "https://opensky-network.org/api/states/all"

ZIP_LENGTHS = {"DE": 5, "US": 5}

TIMEOUT_MESSAGE = "The service did not answer within 10 seconds (timeout). Please try again later."


def build_url(box):
    """makes the url for opensky. box = (lamin, lomin, lamax, lomax)"""
    lamin = box[0]
    lomin = box[1]
    lamax = box[2]
    lomax = box[3]
    url = BASE_URL + "?lamin=" + str(lamin) + "&lomin=" + str(lomin)
    url = url + "&lamax=" + str(lamax) + "&lomax=" + str(lomax)
    return url


def fetch_json(url):
    """gets the json from the url. gives back None if something goes wrong"""
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        if error.code == 429:
            print("The daily limit of the API is reached (HTTP 429). Please try again later.")
        else:
            print("The service answered with an error:", error.code)
    except TimeoutError:
        print(TIMEOUT_MESSAGE)
    except urllib.error.URLError as error:
        if isinstance(error.reason, TimeoutError):
            print(TIMEOUT_MESSAGE)
        else:
            print("No connection to the service. Check your internet access.")
    except ConnectionError:
        print("The connection to the service broke off. Please try again.")
    except json.JSONDecodeError:
        print("The service sent data that is not valid JSON.")
    return None


def is_valid_zip(zip_code, country):
    """checks the zip code before we send a request. gives back True or False"""
    if country not in ZIP_LENGTHS:
        print("Unknown country. Please use DE or US.")
        return False
    if not zip_code.isdigit():
        print("A zip code has only digits.")
        return False
    if len(zip_code) != ZIP_LENGTHS[country]:
        print("A zip code in " + country + " has " + str(ZIP_LENGTHS[country]) + " digits.")
        return False
    return True


def zip_to_coords(zip_code, country):
    """gives back (lat, lon) of a zip code or None"""
    zip_code = zip_code.strip()
    country = country.strip().upper()

    if not is_valid_zip(zip_code, country):
        return None
    url = "https://api.zippopotam.us/" + country.lower() + "/" + zip_code
    data = fetch_json(url)
    if data is None:
        return None
    try:
        place = data["places"][0]
        lat = float(place["latitude"])
        lon = float(place["longitude"])
        if not (-90 <= lat <= 90 and -180 <= lon <= 180):
            print("Could not find the zip code.")
            return None
        return (lat, lon)
    except (KeyError, IndexError, TypeError, ValueError):
        print("Could not find the zip code.")
        return None


def drive_minutes(start, end):
    """gives back how many minutes you drive from start to end, or None"""
    start_lat = start[0]
    start_lon = start[1]
    end_lat = end[0]
    end_lon = end[1]

    url = "https://router.project-osrm.org/route/v1/driving/"
    url = url + str(start_lon) + "," + str(start_lat) + ";" + str(end_lon) + "," + str(end_lat)
    data = fetch_json(url)
    if data is None:
        return None
    try:
        seconds = data["routes"][0]["duration"]
        minutes = round(seconds / 60)
        return minutes
    except (KeyError, IndexError, TypeError):
        print("Could not find a route.")
        return None


def save_sample(data, path):
    """saves the data in a json file so we can test without internet"""
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file)


def load_sample(path):
    """loads the data from the json file again"""
    with open(path, encoding="utf-8") as file:
        return json.load(file)
