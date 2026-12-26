"""Minimal FastMCP client example for Tempo Studio remote MCP server."""
from __future__ import annotations

import asyncio
import os

from fastmcp import Client

MCP_URL = os.environ.get("TEMPO_MCP_URL", "https://tempostudio.tech/mcp/")
TOKEN = os.environ.get("TEMPO_TOKEN")


async def main() -> None:
    headers = {"Authorization": f"Bearer {TOKEN}"} if TOKEN else None
    async with Client(MCP_URL, auth=TOKEN if headers is None else None) as client:
        tools = await client.list_tools()
        print("Tools:", [t.name for t in tools])

        # Direct lookup by 7-digit IBGE municipality code (São Paulo)
        point = await client.call_tool(
            "get_point",
            {
                "ibge": "3550308",
                "sources": ["gfs", "ifs"],
                "vars": ["air_temperature", "precipitation_flux"],
                **({"token": TOKEN} if TOKEN else {}),
            },
        )
        print("Point (IBGE 3550308):", point.structured_content)

        # Active alerts filtered by CEP
        alerts = await client.call_tool(
            "list_alerts",
            {"cep": "01001-000", **({"token": TOKEN} if TOKEN else {})},
        )
        print("Alerts (CEP 01001-000):", alerts.structured_content)


if __name__ == "__main__":
    asyncio.run(main())
