# Emulated Hue Advanced

[![hacs_badge](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/custom-components/hacs)

A modern replacement for Home Assistant's built-in `emulated_hue` integration with UI-based configuration and reliable Alexa control.

## ⚠️ Important: Disable Built-in Emulated Hue First!

Before installing this integration, you MUST disable the built-in `emulated_hue` integration if it's currently active.

## Features

- **UI-First Configuration**: No YAML editing required
- **Stable Device IDs**: Never reuses retired IDs, preventing orphaned Alexa devices  
- **Visual Device Management**: Add, edit, and remove devices through Home Assistant UI
- **100+ Device Support**: Supports many more devices than the built-in integration
- **Development Services**: Hot reload for rapid development

## Installation via HACS

1. Go to HACS → Integrations
2. Click the 3 dots menu → Custom repositories
3. Add repository URL: `https://github.com/alexlenk/emulated-hue-advanced`
4. Category: Integration
5. Click "Add"
6. Find "Emulated Hue Advanced" in HACS and install
7. Restart Home Assistant
8. Go to Settings → Integrations → Add Integration
9. Search for "Emulated Hue Advanced"

## Configuration

1. Set listen port (default: 80 for Alexa compatibility)
2. Configure advertise IP/port if needed
3. Add devices through the integration's device management UI

## Device Management

Access device management through:
- Settings → Integrations → Emulated Hue Advanced → Configure
- Manage Devices → Add/Edit/Delete devices
- Link Home Assistant entities to virtual Hue devices

## Development

This integration includes development services for rapid iteration:

```yaml
# Reload integration after code changes
service: emulated_hue_advanced.reload

# Create test device
service: emulated_hue_advanced.test_create_device
data:
  name: "Test Light"
  entity_id: "light.living_room"

# List all devices  
service: emulated_hue_advanced.test_list_devices
```

## Architecture

- **HueDevice**: Virtual Hue devices with stable IDs
- **HueDeviceManager**: Manages device lifecycle and ID retirement
- **Config Flow**: Modern UI-based setup and device management

## License

MIT License - see LICENSE file for details.