## Emulated Hue Advanced

A modern replacement for Home Assistant's problematic built-in `emulated_hue` integration.

### Key Improvements

- **UI-Based Configuration**: No more YAML configuration files
- **Stable Device IDs**: Retired IDs are never reused, preventing orphaned Alexa devices
- **Visual Device Management**: Add, edit, remove devices through Home Assistant UI
- **100+ Device Support**: Handles many more devices than the original integration

### ⚠️ Important Setup Note

**You MUST disable the built-in `emulated_hue` integration before installing this one!**

The integration will check for conflicts during setup and prevent installation if the old integration is still active.

### Quick Start

1. Install via HACS
2. Restart Home Assistant  
3. Add integration through Settings → Integrations
4. Configure port (default 80 for Alexa compatibility)
5. Add devices through the device management interface
6. Ask Alexa to discover devices

### Device Management

Access through Settings → Integrations → Emulated Hue Advanced → Configure:

- **Add Device**: Create virtual Hue device and link to HA entity
- **Edit Device**: Change Alexa name or relink to different entity  
- **Delete Device**: Permanently retire device ID (never reused)
- **List Devices**: View all devices with status and statistics