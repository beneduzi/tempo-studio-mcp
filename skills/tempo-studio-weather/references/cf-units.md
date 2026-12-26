# CF-1.11 Units & Best Guess

All datalake variables and API/MCP responses follow CF-1.11 canonical units. Convert for display on the client side:

| Variable (`standard_name`) | Canonical Unit | Display Conversion |
|---|---|---|
| `air_temperature` | `K` | `°C = K - 273.15` |
| `precipitation_flux` | `kg m-2 s-1` | `mm/h = value * 3600` |
| `precipitation_amount` | `kg m-2` | `mm = value * 1` |
| `eastward_wind`, `northward_wind` | `m s-1` | `km/h = hypot(u, v) * 3.6` |
| `relative_humidity`, `cloud_area_fraction` | `1` | `% = value * 100` |
| `air_pressure_at_mean_sea_level` | `Pa` | `hPa = Pa / 100` |
| `surface_downwelling_shortwave_flux_in_air` | `W m-2` | `W/m² = value` |

`null` indicates missing data—never coerce `null` to `0`.

## Best Guess Verification

Using the `verify` block returned by `get_point`:

- `MAE_s = mean(|prev_s - obs|)`
- `bias_s = mean(prev_s - obs)`
- `w_s = 1 / (MAE_s + 0.1)`
- Weighted mean across available models using normalized weights `w_s / sum(w)`.
- When no overlapping observations exist, use equal weights across available models.
