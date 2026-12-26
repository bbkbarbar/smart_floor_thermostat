DOMAIN = "smart_floor_thermostat"
PLATFORMS = ["climate", "number", "time"]

CONF_NAME = "name"
CONF_SENSOR = "target_sensor"
CONF_HEATER = "heater"
CONF_CHEAP_POWER_SENSOR = "cheap_power_sensor"

CONF_COLD_TOLERANCE = "cold_tolerance"
CONF_HOT_TOLERANCE = "hot_tolerance"
CONF_MIN_TEMP = "min_temp"
CONF_MAX_TEMP = "max_temp"
CONF_TARGET_TEMP_STEP = "target_temp_step"

CONF_OVERHEAT_DAY = "overheat_day"
CONF_OVERHEAT_NIGHT = "overheat_night"
CONF_NIGHT_START = "night_start"
CONF_NIGHT_END = "night_end"
CONF_MIN_CYCLE_DURATION = "min_cycle_duration"

DEFAULT_COLD_TOLERANCE = 0.2
DEFAULT_HOT_TOLERANCE = 0.2
DEFAULT_MIN_TEMP = 15.0
DEFAULT_MAX_TEMP = 28.0
DEFAULT_STEP = 0.1
DEFAULT_OVERHEAT_DAY = 0.5
DEFAULT_OVERHEAT_NIGHT = 0.1
DEFAULT_NIGHT_START = "22:00:00"
DEFAULT_NIGHT_END = "04:00:00"
DEFAULT_MIN_CYCLE_SECONDS = 300