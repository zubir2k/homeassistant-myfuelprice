"""Tests for Malaysia Fuel Price config flow, coordinator, and sensors."""
from __future__ import annotations

from homeassistant import config_entries
from homeassistant.config_entries import ConfigEntryState
from homeassistant.core import HomeAssistant
from homeassistant.data_entry_flow import FlowResultType
from pytest_homeassistant_custom_component.common import MockConfigEntry
from pytest_homeassistant_custom_component.test_util.aiohttp import AiohttpClientMocker

from custom_components.myfuelprice.const import (
    API_URL,
    CONF_FUEL_TYPES,
    DEFAULT_FUEL_TYPES,
    DOMAIN,
)

SAMPLE_PAYLOAD = [
    {
        "date": "2026-11-26",
        "ron95": 3.47,
        "ron97": 3.75,
        "diesel": 4.47,
        "ron95_skps": 2.05,
        "diesel_budi": 2.1,
        "diesel_skds": 2.15,
        "series_type": "level",
        "ron95_budi95": 1.99,
        "diesel_eastmsia": 4.47,
    },
    {
        "date": "2026-11-26",
        "ron95": -0.25,
        "ron97": -0.25,
        "diesel": 0.10,
        "ron95_skps": 0.0,
        "diesel_budi": 0.0,
        "diesel_skds": 0.0,
        "series_type": "change_weekly",
        "ron95_budi95": 0.0,
        "diesel_eastmsia": -0.25,
    },
]


def _mock_api(aioclient_mock: AiohttpClientMocker, status: int = 200) -> None:
    if status == 200:
        aioclient_mock.get(
            f"{API_URL}?id=fuelprice&sort=-date&limit=4",
            json=SAMPLE_PAYLOAD,
        )
    else:
        aioclient_mock.get(
            f"{API_URL}?id=fuelprice&sort=-date&limit=4",
            status=status,
        )


async def test_setup_and_sensors(
    hass: HomeAssistant, aioclient_mock: AiohttpClientMocker
) -> None:
    """Test entry setup, sensor values, attributes, and effective date."""
    _mock_api(aioclient_mock)
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Malaysia Fuel Price",
        data={},
        options={CONF_FUEL_TYPES: DEFAULT_FUEL_TYPES},
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    assert entry.state is ConfigEntryState.LOADED

    ron95 = hass.states.get("sensor.malaysia_fuel_price_ron95_market")
    assert ron95 is not None
    assert float(ron95.state) == 3.47
    assert ron95.attributes["weekly_change"] == -0.25
    assert ron95.attributes["direction"] == "down"
    assert ron95.attributes["effective_date"] == "2026-11-26"

    diesel = hass.states.get("sensor.malaysia_fuel_price_diesel_peninsular")
    assert diesel is not None
    assert float(diesel.state) == 4.47
    assert diesel.attributes["weekly_change"] == 0.10
    assert diesel.attributes["direction"] == "up"

    budi = hass.states.get("sensor.malaysia_fuel_price_ron95_budi95")
    assert budi is not None
    assert float(budi.state) == 1.99
    assert budi.attributes["direction"] == "unchanged"

    eff = hass.states.get("sensor.malaysia_fuel_price_effective_date")
    assert eff is not None
    assert eff.state == "2026-11-26"


async def test_config_and_options_flow(
    hass: HomeAssistant, aioclient_mock: AiohttpClientMocker
) -> None:
    """Test config flow connection check and options flow tier selection."""
    _mock_api(aioclient_mock, status=500)
    result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert result["type"] is FlowResultType.FORM

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_FUEL_TYPES: ["ron95", "ron97"]}
    )
    assert result["type"] is FlowResultType.FORM
    assert result["errors"] == {"base": "cannot_connect"}

    aioclient_mock.clear_requests()
    _mock_api(aioclient_mock, status=200)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_FUEL_TYPES: ["ron95", "ron97"]}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["options"] == {CONF_FUEL_TYPES: ["ron95", "ron97"]}
    await hass.async_block_till_done()

    entry = hass.config_entries.async_entries(DOMAIN)[0]
    assert entry.unique_id == DOMAIN

    # Test duplicate entry abort via single_instance_allowed
    dup_result = await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )
    assert dup_result["type"] is FlowResultType.ABORT
    assert dup_result["reason"] == "single_instance_allowed"

    opt_result = await hass.config_entries.options.async_init(entry.entry_id)
    assert opt_result["type"] is FlowResultType.FORM
    opt_result = await hass.config_entries.options.async_configure(
        opt_result["flow_id"], {CONF_FUEL_TYPES: ["ron95", "diesel_eastmsia"]}
    )
    assert opt_result["type"] is FlowResultType.CREATE_ENTRY
    assert entry.options == {CONF_FUEL_TYPES: ["ron95", "diesel_eastmsia"]}


async def test_diagnostics(
    hass: HomeAssistant, aioclient_mock: AiohttpClientMocker
) -> None:
    """Test diagnostics returns entry config and latest fuel prices."""
    from custom_components.myfuelprice.diagnostics import (
        async_get_config_entry_diagnostics,
    )

    _mock_api(aioclient_mock)
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Malaysia Fuel Price",
        data={},
        options={CONF_FUEL_TYPES: DEFAULT_FUEL_TYPES},
    )
    entry.add_to_hass(hass)
    assert await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    diag = await async_get_config_entry_diagnostics(hass, entry)

    assert diag["entry"]["entry_id"] == entry.entry_id
    assert diag["fuel_prices"] is not None
    assert diag["fuel_prices"]["effective_date"] == "2026-11-26"
    assert diag["fuel_prices"]["levels"]["ron95"] == 3.47
