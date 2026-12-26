from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant

from .const import (
    DOMAIN,
    PLATFORMS,
    CONF_OVERHEAT_DAY,
    CONF_OVERHEAT_NIGHT,
    CONF_NIGHT_START,
    CONF_NIGHT_END,
)


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Integráció és közös runtime állapot beállítása."""
    cfg = {**entry.data, **entry.options}
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = {
        "overheat_day": float(cfg[CONF_OVERHEAT_DAY]),
        "overheat_night": float(cfg[CONF_OVERHEAT_NIGHT]),
        "night_start": cfg[CONF_NIGHT_START],
        "night_end": cfg[CONF_NIGHT_END],
        "callbacks": [],
    }

    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)
    entry.async_on_unload(entry.add_update_listener(async_reload_entry))
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    unload_ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    if unload_ok:
        hass.data[DOMAIN].pop(entry.entry_id, None)
    return unload_ok


async def async_reload_entry(hass: HomeAssistant, entry: ConfigEntry) -> None:
    await hass.config_entries.async_reload(entry.entry_id)