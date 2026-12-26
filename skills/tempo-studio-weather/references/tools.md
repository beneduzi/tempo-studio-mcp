# Tool Reference

All tools are served over Streamable HTTP at `https://tempostudio.tech/mcp/` and are read-only (`readOnlyHint: true`).

## Location Selectors

`get_point`, `search_location`, and `list_alerts` accept **at most one** location selector per call (`list_alerts` also allows omitting all selectors to return all active alerts in Brazil):

| Selector | Example | Notes |
|---|---|---|
| `lat` + `lon` | `lat=-23.55, lon=-46.63` | Must be provided together; finite `[-90, 90]` / `[-180, 180]`. |
| `ibge` | `ibge="3550308"` | 7-digit Brazilian IBGE municipality code (all 5,571 resolved offline). |
| `municipio` (+ `uf`) | `municipio="Palmas", uf="PR"` | Disambiguates homonyms; defaults to capital/largest when `uf` is omitted. |
| `cep` | `cep="01001-000"` | Brazilian postal code (8 digits, with or without hyphen). BrasilAPI with ViaCEP fallback. |
| `address` | `address="Avenida Paulista, 1000"` | Street address resolved via Nominatim. |
| `q` | `q="Campinas, SP"` | Free-text auto-detect (`lat,lon`, IBGE, CEP, municipality, or address). |

Passing conflicting selectors (e.g., `ibge` and `cep` together, or `lat` without `lon`) returns an error (`422` in REST).

## Compact Point Contract (`v: 1`)

`get_point` returns a single aligned hourly time axis and per-source variable arrays without repeating timestamp keys:

```json
{
  "v": 1,
  "loc": {
    "lat": -23.5505,
    "lon": -46.6333,
    "cell": [45, 37],
    "elev_m": null,
    "label": "São Paulo, São Paulo, Brasil",
    "type": "ibge",
    "ibge": "3550308",
    "municipality": "São Paulo",
    "uf": "SP"
  },
  "time": { "t0": "2026-12-26T00:00:00Z", "dt": 3600, "n": 13 },
  "sources": {
    "gfs": {
      "run": "2026-12-26T00:00:00Z",
      "vars": {
        "air_temperature": {
          "unit": "K",
          "units": "K",
          "standard_name": "air_temperature",
          "data": [294.77, 294.83]
        },
        "precipitation_flux": {
          "unit": "kg m-2 s-1",
          "units": "kg m-2 s-1",
          "standard_name": "precipitation_flux",
          "data": [0.0, 0.0004]
        }
      }
    }
  },
  "verify": {
    "window": { "t0": "2026-12-25T00:00:00Z", "dt": 86400, "n": 1 },
    "stations": [{ "id": "MERGE-SP", "name": "MERGE", "dist_km": 0.0, "precipitation_amount": [2.4] }],
    "prev_runs": { "gfs": { "run": "2026-12-25T00:00:00Z", "precipitation_amount": [3.1] } }
  }
}
```
