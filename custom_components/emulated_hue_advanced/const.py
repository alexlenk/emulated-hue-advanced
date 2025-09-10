"""Constants for Emulated Hue Advanced integration."""

DOMAIN = "emulated_hue_advanced"

# Configuration keys
CONF_LISTEN_PORT = "listen_port"
CONF_UPNP_BIND_MULTICAST = "upnp_bind_multicast"
CONF_ADVERTISE_IP = "advertise_ip"
CONF_ADVERTISE_PORT = "advertise_port"

# Default values
DEFAULT_LISTEN_PORT = 80
DEFAULT_UPNP_BIND_MULTICAST = True

# Storage keys
STORAGE_KEY = f"{DOMAIN}_storage"
STORAGE_VERSION = 1

# Service names
SERVICE_RELOAD = "reload"
SERVICE_CREATE_DEVICE = "test_create_device"
SERVICE_LIST_DEVICES = "test_list_devices"

# Device types supported
SUPPORTED_DOMAINS = [
    "light",
    "switch", 
    "fan",
    "cover",
    "climate",
    "media_player",
    "script",
    "scene",
    "input_boolean",
]

# Hue device states
HUE_STATE_ON = "on"
HUE_STATE_BRI = "bri"
HUE_STATE_HUE = "hue"
HUE_STATE_SAT = "sat"
HUE_STATE_COLORMODE = "colormode"
HUE_STATE_CT = "ct"
HUE_STATE_XY = "xy"
HUE_STATE_REACHABLE = "reachable"