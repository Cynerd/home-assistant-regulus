"""
Runtime data types for regulusbox.

Access pattern: entry.runtime_data.client / entry.runtime_data.coordinator
"""

from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from homeassistant.config_entries import ConfigEntry
    from homeassistant.loader import Integration

    from .api import RegulusBoxApiClient
    from .coordinator import RegulusBoxDataUpdateCoordinator


type RegulusBoxConfigEntry = ConfigEntry[RegulusBoxData]


@dataclass
class RegulusBoxData:
    """Runtime data stored on the config entry after a successful setup."""

    client: RegulusBoxApiClient
    coordinator: RegulusBoxDataUpdateCoordinator
    integration: Integration
