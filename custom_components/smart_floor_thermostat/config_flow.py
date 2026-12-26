from __future__ import annotations

from typing import Any
import voluptuous as vol

from homeassistant import config_entries
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import (
    DOMAIN,
    CONF_NAME,
    CONF_SENSOR,
    CONF_HEATER,
    CONF_CHEAP_POWER_SENSOR,
    CONF_COLD_TOLERANCE,
    CONF_HOT_TOLERANCE,
    CONF_MIN_TEMP,
    CONF_MAX_TEMP,
    CONF_TARGET_TEMP_STEP,
    CONF_OVERHEAT_DAY,
    CONF_OVERHEAT_NIGHT,
    CONF_NIGHT_START,
    CONF_NIGHT_END,
    CONF_MIN_CYCLE_DURATION,
    DEFAULT_COLD_TOLERANCE,
    DEFAULT_HOT_TOLERANCE,
    DEFAULT_MIN_TEMP,
    DEFAULT_MAX_TEMP,
    DEFAULT_STEP,
    DEFAULT_OVERHEAT_DAY,
    DEFAULT_OVERHEAT_NIGHT,
    DEFAULT_NIGHT_START,
    DEFAULT_NIGHT_END,
    DEFAULT_MIN_CYCLE_SECONDS,
)


def _build_schema(defaults: dict[str, Any] | None = None) -> vol.Schema:
    d = defaults or {}
    return vol.Schema(
        {
            vol.Required(CONF_NAME, default=d.get(CONF_NAME, "Padlófűtés")): str,
            vol.Required(CONF_SENSOR, default=d.get(CONF_SENSOR)): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="sensor")
            ),
            vol.Required(CONF_HEATER, default=d.get(CONF_HEATER)): selector.EntitySelector(
                selector.EntitySelectorConfig(domain=["switch", "input_boolean"])
            ),
            vol.Optional(
                CONF_CHEAP_POWER_SENSOR, default=d.get(CONF_CHEAP_POWER_SENSOR)
            ): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="binary_sensor")
            ),
            vol.Required(
                CONF_OVERHEAT_DAY, default=d.get(CONF_OVERHEAT_DAY, DEFAULT_OVERHEAT_DAY)
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=0.0, max=3.0, step=0.1, mode="box")
            ),
            vol.Required(
                CONF_OVERHEAT_NIGHT, default=d.get(CONF_OVERHEAT_NIGHT, DEFAULT_OVERHEAT_NIGHT)
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=0.0, max=3.0, step=0.1, mode="box")
            ),
            vol.Required(
                CONF_NIGHT_START, default=d.get(CONF_NIGHT_START, DEFAULT_NIGHT_START)
            ): selector.TimeSelector(),
            vol.Required(
                CONF_NIGHT_END, default=d.get(CONF_NIGHT_END, DEFAULT_NIGHT_END)
            ): selector.TimeSelector(),
            vol.Required(
                CONF_COLD_TOLERANCE, default=d.get(CONF_COLD_TOLERANCE, DEFAULT_COLD_TOLERANCE)
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=0.0, max=2.0, step=0.1, mode="box")
            ),
            vol.Required(
                CONF_HOT_TOLERANCE, default=d.get(CONF_HOT_TOLERANCE, DEFAULT_HOT_TOLERANCE)
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=0.0, max=2.0, step=0.1, mode="box")
            ),
            vol.Required(
                CONF_MIN_CYCLE_DURATION,
                default=d.get(CONF_MIN_CYCLE_DURATION, DEFAULT_MIN_CYCLE_SECONDS),
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=0, max=3600, step=30, mode="box")
            ),
            vol.Optional(
                CONF_MIN_TEMP, default=d.get(CONF_MIN_TEMP, DEFAULT_MIN_TEMP)
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=5, max=25, step=0.5, mode="box")
            ),
            vol.Optional(
                CONF_MAX_TEMP, default=d.get(CONF_MAX_TEMP, DEFAULT_MAX_TEMP)
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=15, max=35, step=0.5, mode="box")
            ),
            vol.Optional(
                CONF_TARGET_TEMP_STEP, default=d.get(CONF_TARGET_TEMP_STEP, DEFAULT_STEP)
            ): selector.NumberSelector(
                selector.NumberSelectorConfig(min=0.1, max=1.0, step=0.1, mode="box")
            ),
        }
    )


class SmartFloorThermostatConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Telepítő varázsló."""

    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None):
        if user_input is not None:
            return self.async_create_entry(title=user_input[CONF_NAME], data=user_input)
        return self.async_show_form(step_id="user", data_schema=_build_schema())

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: config_entries.ConfigEntry):
        return SmartFloorThermostatOptionsFlow(config_entry)


class SmartFloorThermostatOptionsFlow(config_entries.OptionsFlow):
    """Utólagos beállítások módosítása."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        self._config_entry = config_entry

    async def async_step_init(self, user_input: dict[str, Any] | None = None):
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        current = {**self._config_entry.data, **self._config_entry.options}
        return self.async_show_form(step_id="init", data_schema=_build_schema(current))