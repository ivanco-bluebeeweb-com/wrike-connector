"""Extension declaration, capabilities, health check for Wrike Connector."""
from __future__ import annotations
import json
from imperal_sdk import ChatExtension, Extension

ext = Extension(
    "wrike-connector",
    version="0.1.0",
    display_name="Wrike",
    icon="icon.svg",
    capabilities=["wrike:manage"],
    description="Official Imperal connector for Wrike (C25. Project & Work Management). Manage operations securely."
)

chat = ChatExtension(ext)

@ext.health_check
async def health_check(ctx) -> dict:
    raw = await ctx.secrets.get("wrike_connections")
    try:
        count = len(json.loads(raw)) if raw else 0
    except Exception:
        count = 0
    return {
        "healthy": True,
        "detail": f"{count} Wrike connection(s) configured." if count else "Not connected yet."
    }

# Declared secrets (SDK 6.21.0 manifest parity)
ext.secret(
    name='wrike_connections',
    description='Stored encrypted connections and credentials for wrike-connector',
    required=False,
    write_mode='both',
)
