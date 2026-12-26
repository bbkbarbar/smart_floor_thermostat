from __future__ import annotations

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant

from .const import (
    DOMAIN,
    CONF_NIGHT_END,
    CONF_NIGHT_START,
    CONF_OVERHEAT_BOOST,
    CONF_OVERHEAT_DAY,
    CONF_OVERHEAT_NIGHT,
    DEFAULT_NIGHT_END,
    DEFAULT_NIGHT_START,
    DEFAULT_OVERHEAT_BOOST,
    DEFAULT_OVERHEAT_DAY,
    DEFAULT_OVERHEAT_NIGHT,
)

PLATFORMS: list[Platform] = [Platform.CLIMATE, Platform.NUMBER, Platform.TIME]


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    hass.data.setdefault(DOMAIN, {})
    cfg = {**entry.data, **entry.options}
    hass.data[DOMAIN][entry.entry_id] = {
        "overheat_day": float(cfg.get(CONF_OVERHEAT_DAY, DEFAULT_OVERHEAT_DAY)),
        "overheat_night": float(cfg.get(CONF_OVERHEAT_NIGHT, DEFAULT_OVERHEAT_NIGHT)),
        "overheat_boost": float(cfg.get(CONF_OVERHEAT_BOOST, DEFAULT_OVERHEAT_BOOST)),
        "night_start": cfg.get(CONF_NIGHT_START, DEFAULT_NIGHT_START),
        "night_end": cfg.get(CONF_NIGHT_END, DEFAULT_NIGHT_END),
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