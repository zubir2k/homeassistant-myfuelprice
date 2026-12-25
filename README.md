![Malaysia Fuel Price](custom_components/myfuelprice/brand/logo.png)

[![GitHub Repo stars](https://raw.githubusercontent.com/zubir2k/homeassistant-myfuelprice/badges/stars.svg)](https://github.com/zubir2k/homeassistant-myfuelprice/stargazers)
[![hacs_badge](https://raw.githubusercontent.com/zubir2k/homeassistant-myfuelprice/badges/hacs-default.svg)](https://github.com/hacs/default)
[![hacs_badge](https://raw.githubusercontent.com/zubir2k/homeassistant-myfuelprice/badges/hacs-integration.svg)](https://github.com/hacs/integration)
[![Download Count](https://raw.githubusercontent.com/zubir2k/homeassistant-myfuelprice/badges/installs.svg)](https://analytics.home-assistant.io/)
[![Buy](https://raw.githubusercontent.com/zubir2k/homeassistant-myfuelprice/badges/belanja-coffee.svg)](https://zubirco.de/buymecoffee)
[![GitHub Release](https://raw.githubusercontent.com/zubir2k/homeassistant-myfuelprice/badges/release.svg)](https://github.com/zubir2k/homeassistant-myfuelprice/releases/)

> [!Note]
> Requires Home Assistant 2024.11 or newer. On Home Assistant 2026.11+ it installs from **Settings > Marketplace**.

## Features
- Keyless official weekly Malaysian fuel prices from [data.gov.my](https://data.gov.my/data-catalogue/fuelprice) / OpenDOSM (Ministry of Finance Malaysia)
- Supports all 8 fuel tiers: `RON95 (Market)`, `RON95 (BUDI95)`, `RON95 (SKPS)`, `RON97`, `Diesel (Peninsular)`, `Diesel (East Malaysia)`, `Diesel (BUDI)`, and `Diesel (SKDS)`
- Each sensor exposes `effective_date`, `weekly_change` (`MYR/L`), and `direction` (`up`, `down`, `unchanged`) attributes
- Dedicated `Effective date` sensor (`sensor.malaysia_fuel_price_effective_date`) for Wednesday evening automations
- Configurable fuel tiers via UI Config Flow and Options Flow

## Installation
#### With Marketplace/HACS
[![Open your Home Assistant instance and open a repository inside the Home Assistant Community Store.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=zubir2k&repository=homeassistant-myfuelprice&category=integration)

> [!Tip]
> If you are unable to use the button above, manually add `zubir2k/homeassistant-myfuelprice` as a custom repository (Integration) in HACS.

#### Manual
1. Copy the `myfuelprice` directory from `custom_components` in this repository and place it inside your Home Assistant's `custom_components` directory.
2. Restart Home Assistant.
3. Follow the instructions in the `Setup` section.

> [!WARNING]
> If installing manually, in order to be alerted about new releases, you will need to subscribe to releases from this repository.

## Setup
[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=myfuelprice)

> [!Tip]
> If you are unable to use the button above, follow the steps below:
> 1. Navigate to the Home Assistant Integrations page (**Settings > Devices & services**).
> 2. Click **+ ADD INTEGRATION** in the lower right-hand corner.
> 3. Search for `Malaysia Fuel Price`.
> 4. Select the fuel tiers you want to monitor and submit.
> 5. You can change the enabled fuel tiers later via **Configure**.

## Example Automation
Notify when `RON97` or `Diesel` increases for the upcoming week:
```yaml
alias: Fuel Price Increase Alert
triggers:
  - trigger: state
    entity_id: sensor.malaysia_fuel_price_effective_date
conditions:
  - condition: template
    value_template: "{{ state_attr('sensor.malaysia_fuel_price_ron97', 'direction') == 'up' }}"
actions:
  - action: notify.mobile_app
    data:
      title: "RON97 Going Up"
      message: >
        RON97 is RM {{ states('sensor.malaysia_fuel_price_ron97') }}/L
        ({{ state_attr('sensor.malaysia_fuel_price_ron97', 'weekly_change') }}).
```

## 🗑️ Removal

1. Go to **Settings > Devices & services > Malaysia Fuel Price**, click the three dots menu (⋮), and select **Delete**.
2. Uninstall it from HACS / Marketplace (or delete `custom_components/myfuelprice` from your Home Assistant configuration directory).
3. Restart Home Assistant.

## 🎖️ Credits & Attribution

- Retail fuel price data provided by the **[Ministry of Finance Malaysia](https://www.mof.gov.my/)** via **[data.gov.my](https://data.gov.my/data-catalogue/fuelprice)** / OpenDOSM.
- Python client library powered by **[python-fuelprice](https://pypi.org/project/python-fuelprice/)**.

## 📢 Join us

- [Home Assistant Malaysia](https://www.facebook.com/groups/homeassistantmalaysia)

## 📄 License

Licensed under the [MIT License](LICENSE).

