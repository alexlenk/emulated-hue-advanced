"""Config flow for Emulated Hue Advanced integration."""
import logging
from typing import Any, Dict, Optional

import voluptuous as vol

from homeassistant import config_entries
from homeassistant.const import CONF_NAME
from homeassistant.core import HomeAssistant, callback
from homeassistant.data_entry_flow import FlowResult
from homeassistant.helpers import selector

from .const import (
    DOMAIN,
    CONF_LISTEN_PORT,
    CONF_ADVERTISE_IP,
    CONF_ADVERTISE_PORT,
    DEFAULT_LISTEN_PORT,
)
from .hue_device_manager import HueDeviceManager

_LOGGER = logging.getLogger(__name__)


class EmulatedHueAdvancedConfigFlow(config_entries.ConfigFlow, domain=DOMAIN):
    """Handle a config flow for Emulated Hue Advanced."""

    VERSION = 1

    async def async_step_user(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Handle the initial step."""
        errors = {}

        if user_input is not None:
            # Check for existing emulated_hue integration
            if await self._async_check_existing_emulated_hue():
                errors["base"] = "existing_emulated_hue"
            else:
                # Validate port
                if not await self._async_validate_port(user_input[CONF_LISTEN_PORT]):
                    errors[CONF_LISTEN_PORT] = "port_in_use"
                else:
                    return self.async_create_entry(
                        title="Emulated Hue Advanced",
                        data=user_input,
                    )

        data_schema = vol.Schema({
            vol.Required(CONF_LISTEN_PORT, default=DEFAULT_LISTEN_PORT): vol.All(
                vol.Coerce(int), vol.Range(min=1, max=65535)
            ),
            vol.Optional(CONF_ADVERTISE_IP): str,
            vol.Optional(CONF_ADVERTISE_PORT): vol.All(
                vol.Coerce(int), vol.Range(min=1, max=65535)
            ),
        })

        return self.async_show_form(
            step_id="user",
            data_schema=data_schema,
            errors=errors,
            description_placeholders={
                "warning": "⚠️  Make sure to disable the built-in 'emulated_hue' integration first!"
            },
        )

    async def _async_check_existing_emulated_hue(self) -> bool:
        """Check if the built-in emulated_hue integration is active."""
        for entry in self.hass.config_entries.async_entries():
            if entry.domain == "emulated_hue":
                return True
        return False

    async def _async_validate_port(self, port: int) -> bool:
        """Validate that the port is available."""
        # Basic validation - in a real implementation you'd check if port is actually free
        return True

    @staticmethod
    @callback
    def async_get_options_flow(
        config_entry: config_entries.ConfigEntry,
    ) -> config_entries.OptionsFlow:
        """Get the options flow for this handler."""
        return EmulatedHueAdvancedOptionsFlow(config_entry)


class EmulatedHueAdvancedOptionsFlow(config_entries.OptionsFlow):
    """Handle options flow for Emulated Hue Advanced."""

    def __init__(self, config_entry: config_entries.ConfigEntry) -> None:
        """Initialize options flow."""
        self.config_entry = config_entry

    async def async_step_init(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Manage the options."""
        return self.async_show_menu(
            step_id="init",
            menu_options=["manage_devices", "settings"],
        )

    async def async_step_manage_devices(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Manage Hue devices."""
        return self.async_show_menu(
            step_id="manage_devices",
            menu_options=["add_device", "list_devices", "edit_device", "delete_device"],
        )

    async def async_step_add_device(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Add a new Hue device."""
        errors = {}
        device_manager = self._get_device_manager()

        if user_input is not None:
            try:
                name = user_input["name"]
                entity_id = user_input.get("entity_id")
                
                if entity_id and entity_id == "none":
                    entity_id = None

                await device_manager.async_create_hue_device(name, entity_id)
                
                return self.async_create_entry(
                    title="",
                    data={},
                    description="Device created successfully",
                )
                
            except ValueError as err:
                errors["base"] = str(err)

        # Get available entities
        available_entities = device_manager.get_available_entities()
        entity_options = [{"value": "none", "label": "No entity (manual control)"}]
        entity_options.extend([
            {"value": entity_id, "label": entity_id}
            for entity_id in sorted(available_entities)
        ])

        data_schema = vol.Schema({
            vol.Required("name"): str,
            vol.Optional("entity_id"): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=entity_options,
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
        })

        return self.async_show_form(
            step_id="add_device",
            data_schema=data_schema,
            errors=errors,
        )

    async def async_step_list_devices(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """List all current devices."""
        device_manager = self._get_device_manager()
        devices = device_manager.get_all_devices()
        stats = device_manager.get_stats()

        device_list = []
        for device in sorted(devices, key=lambda d: int(d.hue_id)):
            status = "🔗 Linked" if device.is_linked else "⚪ Unlinked"
            entity_info = f" → {device.entity_id}" if device.entity_id else ""
            device_list.append(f"ID {device.hue_id}: {device.name} {status}{entity_info}")

        device_text = "\n".join(device_list) if device_list else "No devices configured"
        
        stats_text = (
            f"\n\n📊 Statistics:\n"
            f"• Total devices: {stats['total_devices']}\n"
            f"• Linked devices: {stats['linked_devices']}\n"
            f"• Available entities: {stats['available_entities']}\n"
            f"• Retired IDs: {stats['retired_ids']}"
        )

        return self.async_show_form(
            step_id="list_devices",
            data_schema=vol.Schema({}),
            description_placeholders={
                "device_list": device_text + stats_text
            },
        )

    async def async_step_edit_device(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Edit an existing device."""
        device_manager = self._get_device_manager()
        devices = device_manager.get_all_devices()

        if not devices:
            return self.async_show_form(
                step_id="edit_device",
                data_schema=vol.Schema({}),
                errors={"base": "no_devices"},
            )

        if user_input is not None:
            if "device_id" in user_input:
                # First step: select device
                return await self._async_step_edit_device_details(user_input["device_id"])
            else:
                # Second step: update device
                return await self._async_step_update_device(user_input)

        # Show device selection
        device_options = [
            {"value": device.hue_id, "label": f"ID {device.hue_id}: {device.name}"}
            for device in sorted(devices, key=lambda d: int(d.hue_id))
        ]

        data_schema = vol.Schema({
            vol.Required("device_id"): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=device_options,
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
        })

        return self.async_show_form(
            step_id="edit_device",
            data_schema=data_schema,
        )

    async def _async_step_edit_device_details(self, hue_id: str) -> FlowResult:
        """Show device details for editing."""
        device_manager = self._get_device_manager()
        device = device_manager.get_device(hue_id)
        
        if not device:
            return self.async_abort(reason="device_not_found")

        # Get available entities (include current if linked)
        available_entities = device_manager.get_available_entities()
        if device.entity_id:
            available_entities.append(device.entity_id)

        entity_options = [{"value": "none", "label": "No entity (manual control)"}]
        entity_options.extend([
            {"value": entity_id, "label": entity_id}
            for entity_id in sorted(set(available_entities))
        ])

        current_entity = device.entity_id or "none"

        data_schema = vol.Schema({
            vol.Required("hue_id", default=hue_id): str,
            vol.Required("name", default=device.name): str,
            vol.Optional("entity_id", default=current_entity): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=entity_options,
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
        })

        return self.async_show_form(
            step_id="edit_device_details",
            data_schema=data_schema,
        )

    async def _async_step_update_device(self, user_input: Dict[str, Any]) -> FlowResult:
        """Update the selected device."""
        errors = {}
        device_manager = self._get_device_manager()

        try:
            hue_id = user_input["hue_id"]
            name = user_input["name"]
            entity_id = user_input.get("entity_id")
            
            if entity_id == "none":
                entity_id = None

            success = await device_manager.async_update_hue_device(hue_id, name, entity_id)
            
            if success:
                return self.async_create_entry(
                    title="",
                    data={},
                    description="Device updated successfully",
                )
            else:
                errors["base"] = "device_not_found"
                
        except ValueError as err:
            errors["base"] = str(err)

        return self.async_show_form(
            step_id="edit_device_details",
            data_schema=vol.Schema({
                vol.Required("hue_id"): str,
                vol.Required("name"): str,
                vol.Optional("entity_id"): str,
            }),
            errors=errors,
        )

    async def async_step_edit_device_details(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Handle device details editing."""
        if user_input is not None:
            return await self._async_step_update_device(user_input)
        
        # This shouldn't happen in normal flow
        return self.async_abort(reason="unknown_error")

    async def async_step_delete_device(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Delete a device."""
        device_manager = self._get_device_manager()
        devices = device_manager.get_all_devices()

        if not devices:
            return self.async_show_form(
                step_id="delete_device",
                data_schema=vol.Schema({}),
                errors={"base": "no_devices"},
            )

        if user_input is not None:
            hue_id = user_input["device_id"]
            success = await device_manager.async_delete_hue_device(hue_id)
            
            if success:
                return self.async_create_entry(
                    title="",
                    data={},
                    description="Device deleted successfully (ID permanently retired)",
                )
            else:
                return self.async_show_form(
                    step_id="delete_device",
                    data_schema=vol.Schema({}),
                    errors={"base": "device_not_found"},
                )

        # Show device selection
        device_options = [
            {"value": device.hue_id, "label": f"ID {device.hue_id}: {device.name}"}
            for device in sorted(devices, key=lambda d: int(d.hue_id))
        ]

        data_schema = vol.Schema({
            vol.Required("device_id"): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=device_options,
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
        })

        return self.async_show_form(
            step_id="delete_device",
            data_schema=data_schema,
            description_placeholders={
                "warning": "⚠️  Deleted device IDs are permanently retired and never reused."
            },
        )

    async def async_step_settings(
        self, user_input: Optional[Dict[str, Any]] = None
    ) -> FlowResult:
        """Manage integration settings."""
        if user_input is not None:
            return self.async_create_entry(title="", data=user_input)

        current_data = self.config_entry.data
        
        data_schema = vol.Schema({
            vol.Required(
                CONF_LISTEN_PORT, 
                default=current_data.get(CONF_LISTEN_PORT, DEFAULT_LISTEN_PORT)
            ): vol.All(vol.Coerce(int), vol.Range(min=1, max=65535)),
            vol.Optional(
                CONF_ADVERTISE_IP,
                default=current_data.get(CONF_ADVERTISE_IP, "")
            ): str,
            vol.Optional(
                CONF_ADVERTISE_PORT,
                default=current_data.get(CONF_ADVERTISE_PORT, "")
            ): vol.All(vol.Coerce(int), vol.Range(min=1, max=65535)),
        })

        return self.async_show_form(
            step_id="settings",
            data_schema=data_schema,
        )

    def _get_device_manager(self) -> HueDeviceManager:
        """Get the device manager for this config entry."""
        return self.hass.data[DOMAIN][self.config_entry.entry_id]["device_manager"]