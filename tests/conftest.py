"""Fixtures for Malaysia Fuel Price tests."""
from __future__ import annotations

import pytest

try:
    import pycares

    pycares._shutdown_manager.start()
except (ImportError, AttributeError):
    pass


@pytest.fixture(autouse=True)
def auto_enable_custom_integrations(enable_custom_integrations):
    """Enable loading custom integrations in all tests."""
    yield
