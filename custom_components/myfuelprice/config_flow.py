"""Config flow for Malaysia Fuel Price."""
from __future__ import annotations

import logging
from typing import Any

import voluptuous as vol
from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    OptionsFlow,
)
from homeassistant.core import callback
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.selector import (
    SelectOptionDict,
    SelectSelector,
    SelectSelectorConfig,
    SelectSelectorMode,
)

from .api import MyFuelPriceClient, MyFuelPriceError
from .const import CONF_FUEL_TYPES, DEFAULT_FUEL_TYPES, DOMAIN, FUEL_TYPES, NAME

_LOGGER = logging.getLogger(__name__)


def _fuel_types_schema(selected: list[str]) -> vol.Schema:
    options = [SelectOptionDict(value=k, label=v) for k, v in FUEL_TYPES.items()]
    return vol.Schema(
        {
            vol.Required(CONF_FUEL_TYPES, default=selected): SelectSelector(
                SelectSelectorConfig(
                    options=options,
                    mode=SelectSelectorMode.DROPDOWN,
                    multiple=True,
                    sort=False,
                )
            )
        }
    )


class MyFuelPriceConfigFlow(ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Malaysia Fuel Price."""

    VERSION = 1

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Handle the initial step."""
        errors: dict[str, str] = {}
        if user_input is not None:
            selected = user_input.get(CONF_FUEL_TYPES) or DEFAULT_FUEL_TYPES
            try:
                await MyFuelPriceClient(async_get_clientsession(self.hass)).async_get_latest()
            except MyFuelPriceError as err:
                _LOGGER.debug("Could not connect to data.gov.my fuelprice API: %s", err)
                errors["base"] = "cannot_connect"
            else:
                return self.async_create_entry(
                    title=NAME,
                    data={},
                    options={CONF_FUEL_TYPES: selected},
                )

        default = (user_input or {}).get(CONF_FUEL_TYPES) or DEFAULT_FUEL_TYPES
        return self.async_show_form(
            step_id="user",
            data_schema=_fuel_types_schema(default),
            errors=errors,
        )

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        """Get the options flow for this handler."""
        return MyFuelPriceOptionsFlow()


class MyFuelPriceOptionsFlow(OptionsFlow):
    """Handle options for Malaysia Fuel Price."""

    async def async_step_init(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Select which fuel tiers to expose as sensors."""
        entry = self.config_entry
        if user_input is not None:
            selected = user_input.get(CONF_FUEL_TYPES) or DEFAULT_FUEL_TYPES
            options = {**entry.options, CONF_FUEL_TYPES: selected}
            self.hass.config_entries.async_update_entry(entry, options=options)
            self.hass.config_entries.async_schedule_reload(entry.entry_id)
            return self.async_create_entry(data=options)

        current = entry.options.get(CONF_FUEL_TYPES) or DEFAULT_FUEL_TYPES
        return self.async_show_form(
            step_id="init",
            data_schema=_fuel_types_schema(current),
        )
