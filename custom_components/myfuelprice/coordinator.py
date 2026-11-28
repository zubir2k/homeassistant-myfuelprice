"""DataUpdateCoordinator for Malaysia Fuel Price."""
from __future__ import annotations

import logging

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator, UpdateFailed

from .api import FuelPriceData, MyFuelPriceClient, MyFuelPriceError
from .const import DOMAIN, UPDATE_INTERVAL

_LOGGER = logging.getLogger(__name__)

type MyFuelPriceConfigEntry = ConfigEntry[MyFuelPriceCoordinator]


class MyFuelPriceCoordinator(DataUpdateCoordinator[FuelPriceData]):
    """Coordinator that polls weekly fuel prices from data.gov.my."""

    def __init__(self, hass: HomeAssistant, entry: MyFuelPriceConfigEntry) -> None:
        """Initialize the coordinator."""
        super().__init__(
            hass,
            _LOGGER,
            config_entry=entry,
            name=DOMAIN,
            update_interval=UPDATE_INTERVAL,
        )
        self._client = MyFuelPriceClient(async_get_clientsession(hass))

    async def _async_update_data(self) -> FuelPriceData:
        """Fetch latest fuel prices."""
        try:
            return await self._client.async_get_latest()
        except MyFuelPriceError as err:
            raise UpdateFailed(str(err)) from err
