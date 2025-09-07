# Emulated Hue Advanced - Project Requirements

## Project Overview
**Goal:** Create a reliable Home Assistant integration that emulates a Philips Hue bridge for Alexa control, replacing the current problematic emulated_hue integration.

**Key Improvements:**
- UI-based configuration instead of YAML
- Explicit Hue ID management with user control
- No orphaned device entries in Alexa
- >90% test coverage
- HACS compatibility

---

## User Stories & Features

### Epic 1: Core Integration Setup
**Status:** Not Started  
**Priority:** High  
**Goal:** Basic integration infrastructure and setup flow

#### User Story 1.1: Initial Integration Setup
**As a** Home Assistant user  
**I want** to install and configure the Emulated Hue Advanced integration through the UI  
**So that** I can set up Alexa device control without editing YAML files

**Acceptance Criteria:**
- [ ] Integration appears in HA integrations list
- [ ] Config flow guides user through initial setup
- [ ] User can specify listen port and host IP
- [ ] Integration validates network settings
- [ ] Creates config entry in HA storage
- [ ] Detects if old emulated_hue is active and prevents installation
- [ ] Clear error message directing user to disable old integration first

**Implementation Notes:**
- Config flow with network validation
- Default port 80 for Alexa compatibility
- Option to auto-detect local IP
- Check for existing emulated_hue domain in HA config entries
- Validate port availability before starting HTTP server

**Status:** Not Started  
**Priority:** High

---

#### User Story 1.2: HACS Installation
**As a** Home Assistant user  
**I want** to install this integration through HACS  
**So that** I can easily manage updates and installation

**Acceptance Criteria:**
- [ ] HACS-compatible repository structure
- [ ] Proper manifest.json with all required fields
- [ ] Version tags for releases
- [ ] Installation documentation
- [ ] Icon added to Home Assistant brands repository

**Implementation Notes:**
- Submit icon to https://github.com/home-assistant/brands
- Follow brand guidelines for icon design
- Ensure icon appears in HACS and HA integrations list

**Status:** Not Started  
**Priority:** High

---

### Epic 2: Hue Device Management (Hue-Centric Architecture)
**Status:** Not Started  
**Priority:** High  
**Goal:** Manage virtual Hue devices as first-class objects with flexible entity linking

#### User Story 2.1: Create Hue Devices
**As a** Home Assistant user  
**I want** to create virtual Hue devices that Alexa will discover  
**So that** I can have stable voice control with custom Alexa names

**Acceptance Criteria:**
- [ ] Create new Hue device with custom Alexa name
- [ ] System assigns next available Hue ID automatically
- [ ] Preview exactly what Alexa will discover
- [ ] Option to create device without entity link initially
- [ ] Validate Alexa name for voice recognition compatibility
- [ ] Show confirmation with assigned Hue ID

**Implementation Notes:**
- HueDevice data model with ID, name, entity_id, timestamps
- HueDeviceManager for CRUD operations
- Sequential ID assignment with retired ID tracking
- Alexa name validation (no special characters, reasonable length)

**Status:** Not Started  
**Priority:** High

---

#### User Story 2.2: Link Entities to Hue Devices
**As a** Home Assistant user  
**I want** to link Home Assistant entities to my Hue devices  
**So that** voice commands control the actual HA devices

**Acceptance Criteria:**
- [ ] Search and filter HA entities when linking
- [ ] Support all relevant domains (light, switch, script, fan, etc.)
- [ ] Show entity current state and capabilities
- [ ] Allow unlinking entity without deleting Hue device
- [ ] Prevent linking same entity to multiple Hue devices
- [ ] Option to change entity link later

**Implementation Notes:**
- Entity browser with search/filter capabilities
- Domain-based filtering (lights, switches, scripts, etc.)
- Validation to prevent duplicate entity links
- Support for orphaned Hue devices (no entity link)

**Status:** Not Started  
**Priority:** High

---

#### User Story 2.3: Edit Hue Devices
**As a** Home Assistant user  
**I want** to modify my Hue devices after creation  
**So that** I can change Alexa names or relink to different HA entities

**Acceptance Criteria:**
- [ ] Edit Alexa name for existing Hue device
- [ ] Change entity link to different HA entity
- [ ] Remove entity link while keeping Hue device
- [ ] Validation prevents name conflicts with other devices
- [ ] Changes apply immediately without restart
- [ ] Show history of changes for troubleshooting

**Implementation Notes:**
- Options flow for device editing
- Name uniqueness validation
- Entity link change with conflict detection
- Audit trail in device metadata

**Status:** Not Started  
**Priority:** High

---

#### User Story 2.4: Delete Hue Devices
**As a** Home Assistant user  
**I want** to permanently remove Hue devices  
**So that** they disappear from Alexa and free up names for reuse

**Acceptance Criteria:**
- [ ] Delete Hue device with clear confirmation dialog
- [ ] Explain impact: device removed from Alexa, ID retired permanently
- [ ] Hue ID marked as retired and never reused
- [ ] Device disappears from Alexa after discovery refresh
- [ ] Home Assistant entity remains unaffected
- [ ] Show list of retired IDs for transparency

**Implementation Notes:**
- Confirmation dialog with clear explanation
- ID retirement system (never reuse deleted IDs)
- Clean removal from storage and active mappings
- Retired ID tracking for user visibility

**Status:** Not Started  
**Priority:** High

---

#### User Story 2.5: Manage Orphaned Devices
**As a** Home Assistant user  
**I want** to see when Hue devices have broken entity links  
**So that** I can fix or clean up my device mappings

**Acceptance Criteria:**
- [ ] Identify Hue devices with missing/invalid entity links
- [ ] Show clear warning indicators for orphaned devices
- [ ] Option to relink to different entity
- [ ] Option to delete orphaned device
- [ ] Bulk operations for cleaning up multiple orphaned devices
- [ ] Export/import functionality for backup and migration

**Implementation Notes:**
- Regular validation of entity links
- UI indicators for broken links (red warning icons)
- Bulk selection and operations interface
- JSON export/import for device mappings

**Status:** Not Started  
**Priority:** Medium

---

### Epic 3: Alexa Integration
**Status:** Not Started  
**Priority:** High  
**Goal:** Reliable Alexa device discovery and control

#### User Story 3.1: Device Discovery
**As a** Alexa user  
**I want** my exposed Home Assistant devices to be discovered by Alexa  
**So that** I can voice control them

**Acceptance Criteria:**
- [ ] Implements Philips Hue discovery protocol (UPnP/SSDP)
- [ ] Provides proper Hue API endpoints
- [ ] Responds to Alexa device scanning
- [ ] Handles multiple discovery attempts gracefully
- [ ] Works with Alexa app "Discover Devices"

**Implementation Notes:**
- UPnP service advertisement
- Hue bridge API emulation
- Async HTTP server with aiohttp

**Status:** Not Started  
**Priority:** High

---

#### User Story 3.2: Voice Control
**As a** Alexa user  
**I want** to control my Home Assistant devices with voice commands  
**So that** I can turn devices on/off and adjust brightness hands-free

**Acceptance Criteria:**
- [ ] "Alexa, turn on [device]" works
- [ ] "Alexa, turn off [device]" works  
- [ ] "Alexa, dim [device] to 50%" works for dimmable lights
- [ ] Commands execute quickly (<2 seconds)
- [ ] State changes reflect in Home Assistant
- [ ] Works with grouped commands

**Implementation Notes:**
- Hue API state change endpoints
- Proper brightness/on-off mapping
- HA service calls integration

**Status:** Not Started  
**Priority:** High

---

### Epic 4: Documentation & User Guidance
**Status:** Not Started  
**Priority:** Medium  
**Goal:** Clear setup instructions and user documentation

#### User Story 4.1: Setup Documentation
**As a** new user  
**I want** clear instructions on setting up the integration  
**So that** I can successfully replace the old emulated_hue integration

**Acceptance Criteria:**
- [ ] Step-by-step setup guide
- [ ] **Prominent instructions to disable old emulated_hue integration first**
- [ ] Port conflict troubleshooting guide
- [ ] Alexa discovery process documentation
- [ ] Troubleshooting common issues
- [ ] Performance comparison with old integration

**Implementation Notes:**
- README with installation and setup steps
- Warn users about disabling old integration first
- Include screenshots of UI flows

**Status:** Not Started  
**Priority:** Medium

## Non-Functional Requirements

### Performance
- [ ] Device control response time < 2 seconds
- [ ] Support up to 100 exposed devices (vs current ~49 limit)
- [ ] Memory usage < 50MB under normal operation
- [ ] HTTP server handles concurrent Alexa requests efficiently

### Security  
- [ ] No sensitive data logged or exposed
- [ ] Proper input validation on all API endpoints
- [ ] Rate limiting on discovery endpoints
- [ ] Secure storage of configuration data
- [ ] Prevents conflicts with existing emulated_hue integration

### Quality & Testing
- [ ] **>90% test coverage requirement**
- [ ] Unit tests for all core functionality
- [ ] Integration tests with mock Alexa requests
- [ ] Performance regression tests
- [ ] Automated testing in CI/CD pipeline

### Compatibility
- [ ] Home Assistant 2024.1+ support
- [ ] Python 3.11+ compatibility
- [ ] Works with all Alexa device types (Echo, Show, etc.)
- [ ] Compatible with existing HA network configurations

---

## Technical Architecture

### Core Components
- [ ] **Config Flow** - UI-based initial setup (bridge configuration)
- [ ] **Options Flow** - Ongoing Hue device management interface
- [ ] **HueDeviceManager** - CRUD operations for virtual Hue devices
- [ ] **Storage Manager** - Persistent device storage with ID retirement tracking
- [ ] **Hue API Server** - Philips Hue bridge emulation with state synchronization
- [ ] **Discovery Service** - UPnP/SSDP device advertisement for Alexa discovery
- [ ] **Entity Link Manager** - Maps Hue devices to Home Assistant entities

### Development Infrastructure
- [ ] **Development Services** - Hot reload and testing services for rapid development
- [ ] **File Watcher Script** - Automatic integration reload on code changes
- [ ] **VS Code Integration** - Tasks and settings for development workflow
- [ ] **Test Services** - Direct function testing without UI interaction
- [ ] **Debug Logging** - Comprehensive logging configuration for development

### Data Model
```python
@dataclass
class HueDevice:
    id: str                    # Permanent Hue ID (e.g., "9")
    name: str                  # Alexa name (e.g., "Living Room Fan")  
    entity_id: str | None      # Linked HA entity (e.g., "fan.living_room")
    created_at: datetime       # Device creation timestamp
    updated_at: datetime       # Last modification timestamp
    
class HueDeviceRegistry:
    devices: dict[str, HueDevice]      # Active devices by Hue ID
    retired_ids: set[str]              # Never-reuse retired IDs
    next_id: int                       # Next available ID counter
```

### Key Technical Decisions
- **Hue-Centric Architecture**: Virtual Hue devices are first-class objects, not just entity mappings
- **No ID Reuse Policy**: Retired Hue IDs are never recycled to prevent orphaned Alexa entries
- **UI-First Approach**: No YAML configuration required for device management
- **Flexible Entity Linking**: Hue devices can exist without entity links and be relinked dynamically
- **Clean Start Approach**: No migration from old integration (users start fresh)
- **Stable Alexa Identity**: Hue device names and IDs persist independent of HA entity changes

---

### Epic 5: MVP Implementation
**Status:** Not Started  
**Priority:** High  
**Goal:** Minimal viable product with essential Hue device management

#### User Story 5.1: Simple Device Creation (MVP)
**As a** Home Assistant user  
**I want** to quickly create Hue devices with minimal steps  
**So that** I can get basic Alexa control working immediately

**MVP Scope:**
- [ ] Single "Add Device" button in integration options
- [ ] Simple form: Alexa name + entity selection
- [ ] Auto-assign next Hue ID (no manual ID selection)
- [ ] Basic validation (name not empty, entity exists)
- [ ] Immediate save without preview/confirmation

**Implementation Notes:**
- Simplest possible UI flow
- No advanced features (editing names, bulk operations, etc.)
- Focus on core functionality: create device, link entity, assign ID

**Status:** Not Started  
**Priority:** High

---

#### User Story 5.2: Basic Device List (MVP)
**As a** Home Assistant user  
**I want** to see my created Hue devices in a simple list  
**So that** I can verify they were created correctly

**MVP Scope:**
- [ ] List all Hue devices with ID, name, and linked entity
- [ ] Show status: working/orphaned entity link
- [ ] Simple delete button (with confirmation)
- [ ] No editing capabilities in MVP

**Implementation Notes:**
- Read-only list view for MVP
- Delete functionality only (no edit)
- Clear visual indicators for device status

**Status:** Not Started  
**Priority:** High

---

### Epic 6: Developer Experience
**Status:** Not Started  
**Priority:** Medium  
**Goal:** Streamlined development workflow with fast iteration cycles

#### User Story 6.1: Development Services
**As a** developer working on the integration  
**I want** built-in services for testing and reloading  
**So that** I can develop without Home Assistant restarts

**Acceptance Criteria:**
- [ ] `reload` service reloads integration without HA restart
- [ ] `test_create_device` service for testing device creation
- [ ] `test_list_devices` service shows current device state
- [ ] `test_hue_api` service for testing API endpoints
- [ ] Services only available in development/debug mode
- [ ] Clear logging for all development operations

**Implementation Notes:**
- Register services only when HA debug mode is enabled
- Services call internal functions directly for testing
- Comprehensive logging for development feedback
- Auto-cleanup of test services on integration unload

**Status:** Not Started  
**Priority:** Medium

---

#### User Story 6.2: Hot Reloading Setup
**As a** developer  
**I want** automatic integration reloading when code changes  
**So that** I can see changes immediately without manual intervention

**Acceptance Criteria:**
- [ ] File watcher script monitors Python files for changes
- [ ] Automatic service call to reload integration on file change
- [ ] VS Code task integration for one-click reload
- [ ] Debug logging configuration for detailed development feedback
- [ ] Error handling for failed reloads with clear messages
- [ ] Documentation for setting up development environment

**Implementation Notes:**
- Shell script using inotifywait for file monitoring
- REST API calls to HA services for reload
- VS Code tasks.json configuration
- Logger configuration examples

**Status:** Not Started  
**Priority:** Medium

---

#### User Story 6.3: Test Infrastructure Integration
**As a** developer  
**I want** development services to work with the test infrastructure  
**So that** I can validate changes against actual test scenarios

**Acceptance Criteria:**
- [ ] Development services use same code paths as tests
- [ ] Ability to run test scenarios via development services
- [ ] Mock data creation for testing edge cases
- [ ] Integration with pytest fixtures for realistic testing
- [ ] Performance testing capabilities through services
- [ ] Test coverage reporting accessible via service calls

**Implementation Notes:**
- Share test utilities between test suite and dev services
- Mock data generators for various scenarios
- Performance timing in development services
- Coverage integration for development workflow

**Status:** Not Started  
**Priority:** Low

---

## Success Criteria

### Must Have (MVP)
- [ ] HACS installation works
- [ ] Create Hue devices with Alexa names
- [ ] Link devices to Home Assistant entities  
- [ ] Alexa device discovery and basic control
- [ ] Delete devices with ID retirement
- [ ] No orphaned device entries
- [ ] Basic UI for device management

### Should Have (v1.0)  
- [ ] Edit device names and entity links
- [ ] Advanced filtering and search
- [ ] Export/import functionality
- [ ] Orphaned device management
- [ ] Bulk operations
- [ ] Custom integration icon in HA brands repository

### Could Have (Future)
- [ ] Scene support
- [ ] Color control for RGB lights  
- [ ] Google Home compatibility
- [ ] Multi-bridge simulation
- [ ] Device groups and categories
- [ ] Advanced Alexa features (routines, etc.)

---

## Change Log

### 2025-09-06 - Development Infrastructure & Architecture
- **MAJOR CHANGE**: Switched to Hue-centric device management approach
- Added: HueDevice data model as first-class objects
- Added: Flexible entity linking system (devices can exist without entities)
- Added: ID retirement system (never reuse deleted IDs)
- Added: MVP user stories for simple device creation and management
- **Added: Development workflow infrastructure**
  - Development services for hot reloading and testing
  - File watcher script for automatic integration reload
  - VS Code tasks and settings for development workflow
  - Debug logging configuration examples
  - Epic 6: Developer Experience with comprehensive user stories
- Updated: Technical architecture to reflect virtual Hue device paradigm
- Updated: User stories to focus on Hue device CRUD operations
- Decision: Users manage "Hue devices" that link to HA entities, not the reverse
- Decision: Include development services for sub-second iteration cycles

### 2025-09-05 - Initial Requirements  
- Added: Complete user story breakdown for initial entity-centric approach
- Added: Technical architecture outline
- Added: Non-functional requirements with >90% test coverage goal
- Added: Clean start approach (no migration from old integration)

---

*This file tracks all project requirements and user stories. Update status regularly and add new requirements as they emerge.*