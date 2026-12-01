"""Shared constants and paths for the Gaylord lake-crossing case study.
Verify every value against the NWS damage survey / Storm Data before citing it in the paper."""
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "data" / "raw"
PROCESSED = ROOT / "data" / "processed"
FIGS = ROOT / "figures"

EVENT_DATE = "2022-05-20"
# Times in UTC (EDT = UTC-4). Tornado end time from NWS survey: 3:55 PM EDT = 19:55Z.
WINDOW_START = datetime(2022, 5, 20, 15, 0, tzinfo=timezone.utc)   # TODO: adjust once you know when the line formed
WINDOW_END = datetime(2022, 5, 20, 21, 0, tzinfo=timezone.utc)

GAYLORD = (45.0275, -84.6748)          # lat, lon (approximate city center)
TORNADO_END = (45.0579, -84.5611)      # from NWS survey (1 NE Sparr)
# TODO: add TORNADO_START from the survey text

# lat_min, lat_max, lon_min, lon_max covering NE Wisconsin -> Lake Michigan -> northern Lower MI
DOMAIN = (43.0, 46.5, -90.0, -83.0)

RADARS = ["KAPX", "KGRB", "KGRR"]       # TODO: confirm best coverage along the track
