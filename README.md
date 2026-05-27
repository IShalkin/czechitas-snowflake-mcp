# czechitas-snowflake-mcp

Snowflake MCP server pro Czechitas workshop AI agentů.

Připojí GitHub Copilot (nebo jiného agenta podporujícího MCP) ke Snowflake databázi `COURSES.SCH_TEROR`, abys mohla pokládat dotazy v přirozeném jazyce místo psaní SQL.

## Co tu najdeš

- `snowflake_mcp_server.py` — samotný MCP server (Python, stdio)
- `requirements.txt` — Python závislosti (`mcp`, `snowflake-connector-python`)
- `.vscode/mcp.json` — konfigurace pro VS Code (Windows)
- `.vscode/mcp.mac.json` — konfigurace pro VS Code (macOS)
- [`SETUP.md`](SETUP.md) — **návod krok za krokem v češtině**

## Quick start

1. Naklonuj tento repo
2. Otevři ho ve VS Code
3. Postupuj podle [`SETUP.md`](SETUP.md)

## Workshop kontext

Tento MCP používáme druhý den workshopu (středa, blok 03 — „Report z přirozeného jazyka"). Agent se připojí k databázi, najde tabulky a vygeneruje HTML dashboard z dat o teroristických útocích.

Hlavní hub workshopu: https://ishalkin.github.io/czechitas-pixel-agent/hub.html
