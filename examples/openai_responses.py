"""Minimal OpenAI Responses API example using the Tempo Studio REST/MCP contract."""
from __future__ import annotations

import os

import httpx
from openai import OpenAI

API_BASE = os.environ.get("TEMPO_API_URL", "https://tempostudio.tech").rstrip("/")
TOKEN = os.environ["TEMPO_TOKEN"]
HEADERS = {"Authorization": f"Bearer {TOKEN}"}

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_point",
            "description": "Get hourly weather forecast by lat+lon, ibge, municipio (+uf), cep, address or q.",
            "parameters": {
                "type": "object",
                "properties": {
                    "ibge": {"type": "string"},
                    "municipio": {"type": "string"},
                    "uf": {"type": "string"},
                    "cep": {"type": "string"},
                    "address": {"type": "string"},
                    "q": {"type": "string"},
                    "lat": {"type": "number"},
                    "lon": {"type": "number"},
                },
                "additionalProperties": False,
            },
        },
    }
]


def call_tempo(args: dict) -> dict:
    r = httpx.get(f"{API_BASE}/v1/point", params=args, headers=HEADERS, timeout=30)
    r.raise_for_status()
    return r.json()


def main() -> None:
    client = OpenAI()
    resp = client.responses.create(
        model="gpt-4.1-mini",
        input="Qual a previsão de chuva para o município IBGE 3550308 nas próximas horas?",
        tools=TOOLS,
    )
    print(resp.output_text)


if __name__ == "__main__":
    main()
