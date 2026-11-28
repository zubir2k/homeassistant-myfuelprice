# Malaysia Fuel Price (`homeassistant-myfuelprice`)

[![hacs_badge](https://img.shields.io/badge/HACS-Integration-41BDF5.svg)](https://github.com/hacs/integration)

Home Assistant custom integration for weekly Malaysian retail fuel prices (RON95, RON95 BUDI95, RON95 SKPS, RON97, and Diesel tiers) from [data.gov.my](https://data.gov.my/data-catalogue/fuelprice) / OpenDOSM.

## Features
- **Keyless official data** from `api.data.gov.my/data-catalogue?id=fuelprice`
- **Weekly price & delta tracking:** Each sensor exposes `effective_date`, `weekly_change` (MYR/L), and `direction` (`up`, `down`, `unchanged`)
- **Configurable fuel tiers** via UI Config Flow & Options Flow
- **Effective Date sensor** (`sensor.malaysia_fuel_price_effective_date`) to trigger Wednesday evening refuel/wait automations

## Example Automation
Notify when RON97 or Diesel increases for the upcoming week:
```yaml
alias: Fuel Price Increase Alert
trigger:
  - platform: state
    entity_id: sensor.malaysia_fuel_price_effective_date
condition:
  - condition: template
    value_template: "{{ state_attr('sensor.malaysia_fuel_price_ron97', 'direction') == 'up' }}"
action:
  - service: notify.mobile_app
    data:
      title: "RON97 Going Up"
      message: >
        RON97 is RM {{ states('sensor.malaysia_fuel_price_ron97') }}/L
        ({{ state_attr('sensor.malaysia_fuel_price_ron97', 'weekly_change') }}).
```
