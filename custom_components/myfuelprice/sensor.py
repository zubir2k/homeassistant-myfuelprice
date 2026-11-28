"""Sensor platform for Malaysia Fuel Price."""
from __future__ import annotations

from datetime import date
from typing import Any

from homeassistant.components.sensor import (
    SensorDeviceClass,
    SensorEntity,
    SensorStateClass,
)
from homeassistant.core import HomeAssistant
from homeassistant.helpers.device_registry import DeviceEntryType, DeviceInfo
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import (
    ATTRIBUTION,
    CONF_FUEL_TYPES,
    CONFIGURATION_URL,
    DEFAULT_FUEL_TYPES,
    DOMAIN,
    FUEL_TYPES,
    MANUFACTURER,
    NAME,
)
from .coordinator import MyFuelPriceConfigEntry, MyFuelPriceCoordinator

PARALLEL_UPDATES = 0


def _device_info(entry: MyFuelPriceConfigEntry) -> DeviceInfo:
    return DeviceInfo(
        identifiers={(DOMAIN, entry.entry_id)},
        name=NAME,
        manufacturer=MANUFACTURER,
        model="Weekly Fuel Prices",
        entry_type=DeviceEntryType.SERVICE,
        configuration_url=CONFIGURATION_URL,
    )


def _direction(change: float | None) -> str | None:
    if change is None:
        return None
    if change > 0:
        return "up"
    if change < 0:
        return "down"
    return "unchanged"


async def async_setup_entry(
    hass: HomeAssistant,
    entry: MyFuelPriceConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up Malaysia Fuel Price sensors from a config entry."""
    coordinator = entry.runtime_data
    selected = entry.options.get(CONF_FUEL_TYPES) or DEFAULT_FUEL_TYPES
    entities: list[SensorEntity] = [
        MyFuelPriceSensor(coordinator, entry, fuel_key)
        for fuel_key in selected
        if fuel_key in FUEL_TYPES
    ]
    entities.append(MyFuelEffectiveDateSensor(coordinator, entry))
    async_add_entities(entities)


class MyFuelPriceSensor(CoordinatorEntity[MyFuelPriceCoordinator], SensorEntity):
    """Sensor for one Malaysian fuel price tier (MYR/L)."""

    _attr_has_entity_name = True
    _attr_attribution = ATTRIBUTION
    _attr_icon = "mdi:gas-station"
    _attr_native_unit_of_measurement = "MYR/L"
    _attr_state_class = SensorStateClass.MEASUREMENT
    _attr_suggested_display_precision = 2

    def __init__(
        self,
        coordinator: MyFuelPriceCoordinator,
        entry: MyFuelPriceConfigEntry,
        fuel_key: str,
    ) -> None:
        """Initialize the fuel price sensor."""
        super().__init__(coordinator)
        self._fuel_key = fuel_key
        self._attr_unique_id = f"{DOMAIN}_{fuel_key}"
        self._attr_translation_key = fuel_key
        self._attr_device_info = _device_info(entry)

    @property
    def native_value(self) -> float | None:
        return self.coordinator.data.levels.get(self._fuel_key)

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        change = self.coordinator.data.changes.get(self._fuel_key)
        return {
            "effective_date": self.coordinator.data.effective_date,
            "weekly_change": change,
            "direction": _direction(change),
        }


class MyFuelEffectiveDateSensor(CoordinatorEntity[MyFuelPriceCoordinator], SensorEntity):
    """Sensor showing the effective date of the current weekly fuel prices."""

    _attr_has_entity_name = True
    _attr_attribution = ATTRIBUTION
    _attr_device_class = SensorDeviceClass.DATE
    _attr_icon = "mdi:calendar-clock"
    _attr_translation_key = "effective_date"

    def __init__(
        self,
        coordinator: MyFuelPriceCoordinator,
        entry: MyFuelPriceConfigEntry,
    ) -> None:
        """Initialize the effective date sensor."""
        super().__init__(coordinator)
        self._attr_unique_id = f"{DOMAIN}_effective_date"
        self._attr_device_info = _device_info(entry)

    @property
    def native_value(self) -> date | None:
        try:
            return date.fromisoformat(self.coordinator.data.effective_date)
        except ValueError:
            return None
