"""Hue device representation for Emulated Hue Advanced."""
from dataclasses import dataclass
from typing import Any, Optional
import uuid

from homeassistant.core import HomeAssistant, State
from homeassistant.const import (
    STATE_ON, 
    STATE_OFF, 
    ATTR_BRIGHTNESS,
    ATTR_HS_COLOR,
    ATTR_COLOR_TEMP,
)


@dataclass
class HueDevice:
    """Represents a virtual Hue device that maps to a Home Assistant entity."""
    
    hue_id: str
    name: str
    entity_id: Optional[str] = None
    device_type: str = "light"
    created_at: str = ""
    modified_at: str = ""
    
    def __post_init__(self):
        """Set timestamps if not provided."""
        import datetime
        now = datetime.datetime.now().isoformat()
        if not self.created_at:
            self.created_at = now
        if not self.modified_at:
            self.modified_at = now
    
    @property
    def is_linked(self) -> bool:
        """Check if device is linked to a Home Assistant entity."""
        return self.entity_id is not None
    
    @property
    def unique_id(self) -> str:
        """Return unique ID for this Hue device."""
        return f"emulated_hue_advanced_{self.hue_id}"
    
    def to_dict(self) -> dict[str, Any]:
        """Convert to dictionary for storage."""
        return {
            "hue_id": self.hue_id,
            "name": self.name,
            "entity_id": self.entity_id,
            "device_type": self.device_type,
            "created_at": self.created_at,
            "modified_at": self.modified_at,
        }
    
    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "HueDevice":
        """Create from dictionary data."""
        return cls(
            hue_id=data["hue_id"],
            name=data["name"],
            entity_id=data.get("entity_id"),
            device_type=data.get("device_type", "light"),
            created_at=data.get("created_at", ""),
            modified_at=data.get("modified_at", ""),
        )
    
    def get_hue_state(self, hass: HomeAssistant) -> dict[str, Any]:
        """Get current Hue-compatible state from Home Assistant entity."""
        if not self.entity_id:
            return {
                "on": False,
                "reachable": False,
                "bri": 0,
            }
        
        state = hass.states.get(self.entity_id)
        if not state:
            return {
                "on": False,
                "reachable": False,
                "bri": 0,
            }
        
        # Convert HA state to Hue format
        hue_state = {
            "on": state.state == STATE_ON,
            "reachable": True,
        }
        
        # Add brightness if available
        if ATTR_BRIGHTNESS in state.attributes:
            # Convert 0-255 to 1-254 (Hue range)
            brightness = state.attributes[ATTR_BRIGHTNESS]
            hue_state["bri"] = max(1, min(254, int(brightness)))
        elif state.state == STATE_ON:
            hue_state["bri"] = 254
        else:
            hue_state["bri"] = 0
        
        # Add color information if available
        if ATTR_HS_COLOR in state.attributes:
            h, s = state.attributes[ATTR_HS_COLOR]
            hue_state["hue"] = int(h / 360 * 65535)  # Convert to 0-65535
            hue_state["sat"] = int(s / 100 * 254)    # Convert to 0-254
            hue_state["colormode"] = "hs"
        elif ATTR_COLOR_TEMP in state.attributes:
            # Convert Kelvin to mired
            kelvin = state.attributes[ATTR_COLOR_TEMP]
            hue_state["ct"] = int(1000000 / kelvin)
            hue_state["colormode"] = "ct"
        
        return hue_state
    
    def update_name(self, new_name: str) -> None:
        """Update the device name."""
        import datetime
        self.name = new_name
        self.modified_at = datetime.datetime.now().isoformat()
    
    def update_entity_link(self, entity_id: Optional[str]) -> None:
        """Update the linked Home Assistant entity."""
        import datetime
        self.entity_id = entity_id
        self.modified_at = datetime.datetime.now().isoformat()