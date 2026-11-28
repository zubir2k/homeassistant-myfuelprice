"""Constants for the Malaysia Fuel Price integration."""
from __future__ import annotations

from datetime import timedelta
from typing import Final

DOMAIN: Final = "myfuelprice"
NAME: Final = "Malaysia Fuel Price"
MANUFACTURER: Final = "Ministry of Finance Malaysia"
CONFIGURATION_URL: Final = "https://data.gov.my/data-catalogue/fuelprice"
ATTRIBUTION: Final = "Data provided by data.gov.my / OpenDOSM (Ministry of Finance Malaysia)"

API_URL: Final = "https://api.data.gov.my/data-catalogue"
API_PARAMS: Final[dict[str, str]] = {
    "id": "fuelprice",
    "sort": "-date",
    "limit": "4",
}
REQUEST_TIMEOUT: Final = 15
UPDATE_INTERVAL: Final = timedelta(hours=1)

CONF_FUEL_TYPES: Final = "fuel_types"

FUEL_TYPES: Final[dict[str, str]] = {
    "ron95": "RON95 (Market)",
    "ron95_budi95": "RON95 (BUDI95)",
    "ron95_skps": "RON95 (SKPS)",
    "ron97": "RON97",
    "diesel": "Diesel (Peninsular)",
    "diesel_eastmsia": "Diesel (East Malaysia)",
    "diesel_budi": "Diesel (BUDI)",
    "diesel_skds": "Diesel (SKDS)",
}

DEFAULT_FUEL_TYPES: Final[list[str]] = [
    "ron95",
    "ron95_budi95",
    "ron97",
    "diesel",
]
