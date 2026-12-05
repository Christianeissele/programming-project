# Airport Planner

Group 03, Global API Project, Introduction to Python Programming
Carl Christian Eißele, Ihsan Demirtas, Tyrique Davis

## Purpose

The Airport Planner tells you when to leave for the airport.

- **Pickup mode:** you enter a flight number. The program gets the live position of the plane from the OpenSky Network, estimates the landing time and tells you when to leave to pick someone up.
- **Departure mode:** you enter your departure time. The program counts back and tells you when to leave to catch your flight.

Instead of the drive time you can enter a ZIP code (Germany or USA). The drive time then comes from Zippopotam.us and OSRM. Every time is shown in the airport's time zone and in the partner time zone (Germany or US Central). Every result is saved to `reports/leave_log.csv`.

## How to install and run

You need Python 3.9 or newer. No extra packages are needed, the program only uses the Python standard library. All APIs are free and need no key.

```
git clone https://github.com/Christianeissele/programming-project.git
cd programming-project
python3 main.py
```

On Windows use `python` instead of `python3`. Python's `zoneinfo` needs an IANA time-zone database on the computer.

Run the tests (they do not call any API):

```
python3 -m tests.test_main
python3 -m tests.test_flights
```

## Example session

```
Mode (pickup/departure): pickup
Flight number: DLH713
Airport (ICAO code): EDDF
Minutes from landing until the passenger is at the exit [30]:
Drive time in minutes (or press Enter to use a ZIP code): 35
Safety margin in minutes [10]:

DLH713 is 172 km from Frankfurt, 180 m/s.
Estimated landing: 18:45 CET (11:45 CST)
Passenger at exit: 19:15 CET (12:15 CST)
Leave at: 18:30 CET (11:30 CST)
Estimate only, not an official arrival time.
Saved to reports/leave_log.csv
```

A sample output file from our test runs is in `sample_output/leave_log.csv`.

## Known limitations

- OpenSky cannot search by flight number, so the program asks for all aircraft in an area around the airport and searches for the callsign itself.
- Some flights use a callsign that is different from the flight number (for example DLH4AB). Then you have to enter the callsign, which you can find on a flight tracking website.
- Codeshare flight numbers (for example a United number on a Lufthansa flight) are not found.
- Flights more than about 1,500 km away and flights over the ocean are often not in the data. Check again closer to the landing.
- The program does not check where a flight is going, because the live data has no destination.
- The landing time is an estimate. It does not include wind, holding patterns or the landing direction.
- Only the airlines and airports in the dictionaries in `main.py` are supported.
- The OpenSky API allows about 100 runs per day without an account.

## Who wrote which module

| File | Author | Content |
|---|---|---|
| `api_client.py` | Ihsan Demirtas | Requests to OpenSky, Zippopotam.us and OSRM, error handling. `build_url` and `fetch_json` are based on the starter code from the project brief. |
| `flights.py` | Carl Christian Eißele | Callsign conversion, parsing the OpenSky data, finding the flight, distance and landing estimate |
| `main.py` | Tyrique Davis | User input and validation, both modes, output in two time zones, CSV report |
| `tests/` | Carl Christian Eißele | Assert tests for `flights.py` and `main.py` |

## AI use

Claude was used for English wording in the design document. Codex assisted with the final code changes, testing, README and final report. Each team member remains responsible for understanding their own work.
