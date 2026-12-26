# Tempo Studio Weather — MCP Server & Agent Skill

Remote [Model Context Protocol (MCP)](https://modelcontextprotocol.io) server and portable [Agent Skill](https://agentskills.io) for **Tempo Studio** weather forecasts, observations, GOES-19 satellite metadata, and active severe weather alerts in **Brazil and South America**.

- **Endpoint (Streamable HTTP):** `https://tempostudio.tech/mcp/`
- **Authentication:** OAuth 2.1 (Dynamic Client Registration + PKCE S256) or free Bearer token from [`tempostudio.tech/account.html`](https://tempostudio.tech/account.html)
- **Developer Docs:** [`tempostudio.tech/developers.html`](https://tempostudio.tech/developers.html) · [`openapi.json`](https://tempostudio.tech/openapi.json) · [`llms.txt`](https://tempostudio.tech/llms.txt)
- **Interactive Map:** [`tempostudio.tech`](https://tempostudio.tech)

## Tools (all read-only)

| Tool | Description |
|---|---|
| `list_sources` | Forecast models (`gfs`, `ifs`, `aifs`, `icon`), observations (`merge`, `obs_temp`), latest runs, CF-1.11 units, and GOES-19 metadata. |
| `search_location` | Resolve `lat+lon`, 7-digit Brazilian IBGE code (5,571 municipalities offline), `municipio` (+ `uf`), `cep`, `address`, or free-text `q`. |
| `get_point` | Compact hourly forecast and observation time series with `verify` block. Accepts any location selector directly. |
| `get_layer_meta` | Map layer metadata, color scales, and GOES-19 satellite channels (`ir`, `vis`, `truecolor`). |
| `list_alerts` | Active INMET/CEMADEN severe weather alerts (CAP-style), optionally filtered by location. |

## Quick Setup

### Claude Code / Cursor / VS Code / OpenCode (`.mcp.json`)

```json
{
  "mcpServers": {
    "tempo-studio": {
      "type": "http",
      "url": "https://tempostudio.tech/mcp/"
    }
  }
}
```

### Install the Agent Skill (`agentskills.io`)

```bash
npx skills add beneduzi/tempo-studio-mcp
```

Skill files live under [`skills/tempo-studio-weather/`](skills/tempo-studio-weather/SKILL.md) with progressive-disclosure references in `references/tools.md` and `references/cf-units.md`.

### REST & GraphQL

The exact same location selectors (`lat+lon`, `ibge`, `municipio`+`uf`, `cep`, `endereco`/`address`, `q`) are also available on:
- **REST:** `GET /v1/point`, `GET /v1/search`, `GET /v1/alerts`, `GET /v1/alerts/h3`
- **GraphQL:** `POST /graphql` (`point`, `search`, `alerts`, `catalog`)

## Examples

- [`examples/fastmcp_client.py`](examples/fastmcp_client.py) — FastMCP Python client calling `get_point` by IBGE code and `list_alerts` by CEP.
- [`examples/openai_responses.py`](examples/openai_responses.py) — OpenAI Responses API function-calling example.

## Policies & License

- Privacy (LGPD): [`tempostudio.tech/privacy.html`](https://tempostudio.tech/privacy.html)
- Terms of Use: [`tempostudio.tech/terms.html`](https://tempostudio.tech/terms.html)
- Cookies: [`tempostudio.tech/cookies.html`](https://tempostudio.tech/cookies.html)
- License: [MIT](LICENSE)
