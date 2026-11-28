# Changelog

## v1.0.2

- Standardize config flow with explicit `unique_id` handling and duplicate entry abort
- Implement canonical Home Assistant `OptionsFlow` update listener pattern
- Standardize GitHub Actions workflow naming (`hassfest.yml`)

## v1.0.1

- Added MY Fuel Price brand icon and logo assets (`custom_components/myfuelprice/brand/`)
- Standardized README with brand logo header, badges, and setup instructions

## v1.0.0

- Initial release of Malaysia Fuel Price (`myfuelprice`)
- Supports all 8 Malaysian fuel tiers from `data.gov.my` (`ron95`, `ron95_budi95`, `ron95_skps`, `ron97`, `diesel`, `diesel_eastmsia`, `diesel_budi`, `diesel_skds`)
- Exposes weekly price (`MYR/L`), `weekly_change`, `direction`, `effective_date`, and UI Options Flow
