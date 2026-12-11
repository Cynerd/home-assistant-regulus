"""Switch platform for regulusbox."""

from typing import TYPE_CHECKING

from .example_switch import ENTITY_DESCRIPTIONS, RegulusBoxSwitch

# Acts on the device: the coordinator does not limit outbound calls.
PARALLEL_UPDATES = 1

if TYPE_CHECKING:
    from custom_components.regulusbox.data import RegulusBoxConfigEntry
    from homeassistant.core import HomeAssistant
    from homeassistant.helpers.entity_platform import AddEntitiesCallback


async def async_setup_entry(
    hass: HomeAssistant,
    entry: RegulusBoxConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    """Set up the switch platform."""
    async_add_entities(
        RegulusBoxSwitch(entry.runtime_data.coordinator, description) for description in ENTITY_DESCRIPTIONS
    )
