"""Emulated Hue Advanced integration for Home Assistant."""
import logging
from typing import Any

from homeassistant.config_entries import ConfigEntry
from homeassistant.const import Platform
from homeassistant.core import HomeAssistant, ServiceCall
from homeassistant.helpers import device_registry as dr
from homeassistant.helpers.typing import ConfigType

from .const import DOMAIN, SERVICE_RELOAD, SERVICE_CREATE_DEVICE, SERVICE_LIST_DEVICES
from .hue_device_manager import HueDeviceManager

_LOGGER = logging.getLogger(__name__)

PLATFORMS: list[Platform] = []


async def async_setup(hass: HomeAssistant, config: ConfigType) -> bool:
    """Set up the Emulated Hue Advanced component."""
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Set up Emulated Hue Advanced from a config entry."""
    _LOGGER.info("Setting up Emulated Hue Advanced integration")
    
    # Initialize device manager
    device_manager = HueDeviceManager(hass, entry)
    await device_manager.async_setup()
    
    # Store in hass data
    hass.data.setdefault(DOMAIN, {})
    hass.data[DOMAIN][entry.entry_id] = {
        "device_manager": device_manager,
    }
    
    # Register development services
    await _async_register_services(hass, device_manager)
    
    _LOGGER.info("Emulated Hue Advanced setup complete")
    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    """Unload a config entry."""
    _LOGGER.info("Unloading Emulated Hue Advanced integration")
    
    # Clean up device manager
    if entry.entry_id in hass.data[DOMAIN]:
        device_manager = hass.data[DOMAIN][entry.entry_id]["device_manager"]
        await device_manager.async_cleanup()
        
    # Remove from hass data
    hass.data[DOMAIN].pop(entry.entry_id, None)
    
    # Remove services if this was the last entry
    if not hass.data[DOMAIN]:
        hass.services.async_remove(DOMAIN, SERVICE_RELOAD)
        hass.services.async_remove(DOMAIN, SERVICE_CREATE_DEVICE)
        hass.services.async_remove(DOMAIN, SERVICE_LIST_DEVICES)
    
    return True


async def _async_register_services(
    hass: HomeAssistant, device_manager: HueDeviceManager
) -> None:
    """Register development and testing services."""
    
    async def reload_service(call: ServiceCall) -> None:
        """Reload the integration."""
        _LOGGER.info("Reloading Emulated Hue Advanced integration")
        await device_manager.async_reload()
    
    async def create_device_service(call: ServiceCall) -> None:
        """Create a test device."""
        name = call.data.get("name", "Test Device")
        entity_id = call.data.get("entity_id")
        
        device = await device_manager.async_create_hue_device(name, entity_id)
        _LOGGER.info("Created test device: %s (ID: %s)", device.name, device.hue_id)
    
    async def list_devices_service(call: ServiceCall) -> None:
        """List all current devices."""
        devices = device_manager.get_all_devices()
        _LOGGER.info("Current devices: %s", [
            f"{d.name} (ID: {d.hue_id}, Entity: {d.entity_id})" 
            for d in devices
        ])
    
    hass.services.async_register(DOMAIN, SERVICE_RELOAD, reload_service)
    hass.services.async_register(DOMAIN, SERVICE_CREATE_DEVICE, create_device_service)
    hass.services.async_register(DOMAIN, SERVICE_LIST_DEVICES, list_devices_service)