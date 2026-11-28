"""API client wrapper for Malaysia Fuel Price (re-exported from python-fuelprice)."""
from __future__ import annotations

import aiohttp
from fuelprice import FuelPriceClient, FuelPriceData, FuelPriceError

__all__ = [
    "FuelPriceData",
    "MyFuelPriceClient",
    "MyFuelPriceError",
]

MyFuelPriceError = FuelPriceError


class MyFuelPriceClient(FuelPriceClient):
    """Home Assistant compatible wrapper around FuelPriceClient."""

    def __init__(self, session: aiohttp.ClientSession) -> None:
        """Initialize the client with Home Assistant's shared session."""
        super().__init__(session=session)
