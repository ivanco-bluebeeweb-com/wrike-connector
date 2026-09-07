"""Connection lifecycle handlers for Wrike Connector."""
from __future__ import annotations
import json, uuid
from imperal_sdk import ActionResult
from app import chat
from schemas import (
    ConnectWrikeParams, DisconnectWrikeParams, NoParams,
    ConnectionList, WrikeConnection, ConnectResult, DisconnectResult,
    HealthAuditResult, AuditHealthParams
)
from wrike_client import WrikeClient

SECRET_KEY = "wrike_connections"

async def _load_connections(ctx) -> list[dict]:
    raw = await ctx.secrets.get(SECRET_KEY)
    if not raw:
        return []
    try:
        return json.loads(raw)
    except Exception:
        return []

async def _save_connections(ctx, connections: list[dict]) -> None:
    await ctx.secrets.set(SECRET_KEY, json.dumps(connections))

async def resolve_client(ctx, connection_id: str = "") -> WrikeClient:
    connections = await _load_connections(ctx)
    if not connections:
        raise ValueError("No Wrike connections found. Please connect an account first.")
    if connection_id:
        for c in connections:
            if c.get("id") == connection_id:
                return WrikeClient(permanent_token=c["permanent_token"], host=c.get("host", "www.wrike.com"))
        raise ValueError(f"Connection ID {connection_id} not found.")
    c = connections[0]
    return WrikeClient(permanent_token=c["permanent_token"], host=c.get("host", "www.wrike.com"))

@chat.function(
    "connect_wrike",
    "Connect your own Wrike account by saving your Permanent Access Token.",
    action_type="write",
    chain_callable=True,
    event="wrike-connector.connect_wrike",
    effects=["create:connection"],
    data_model=ConnectResult
)
async def connect_wrike(ctx, params: ConnectWrikeParams) -> ActionResult:
    """Connect a Wrike account."""
    client = WrikeClient(permanent_token=params.permanent_token, host=params.host)
    try:
        user_info = await client.get_user()
    except Exception as e:
        return ActionResult.error(f"Failed to authenticate with Wrike: {e}")

    conn_id = str(uuid.uuid4())[:8]
    label = params.label or f"Wrike ({user_info.get('firstName', '')} {user_info.get('lastName', '')})".strip() or f"Wrike {conn_id}"

    connections = await _load_connections(ctx)
    connections.append({
        "id": conn_id,
        "label": label,
        "permanent_token": params.permanent_token,
        "host": params.host
    })
    await _save_connections(ctx, connections)

    return ActionResult.success(
        ConnectResult(id=conn_id, label=label, status="connected"),
        summary=f"Connected to Wrike account: {label}."
    )

@chat.function(
    "list_connections",
    "List connected Wrike accounts without exposing credentials.",
    action_type="read",
    chain_callable=True,
    data_model=ConnectionList
)
async def list_connections(ctx, params: NoParams) -> ActionResult:
    """List connected Wrike accounts."""
    conns = await _load_connections(ctx)
    items = [
        WrikeConnection(id=c["id"], label=c.get("label", c["id"]), host=c.get("host", "www.wrike.com"), status="connected")
        for c in conns
    ]
    return ActionResult.success(
        ConnectionList(connections=items, count=len(items)),
        summary=f"Found {len(items)} Wrike connection(s)."
    )

@chat.function(
    "disconnect_wrike",
    "Disconnect a Wrike account.",
    action_type="write",
    chain_callable=True,
    event="wrike-connector.disconnect_wrike",
    effects=["delete:connection"],
    data_model=DisconnectResult
)
async def disconnect_wrike(ctx, params: DisconnectWrikeParams) -> ActionResult:
    """Disconnect Wrike."""
    conns = await _load_connections(ctx)
    remaining = [c for c in conns if c.get("id") != params.connection_id]
    if len(remaining) == len(conns):
        return ActionResult.error(f"Connection {params.connection_id} not found.")
    await _save_connections(ctx, remaining)
    return ActionResult.success(
        DisconnectResult(success=True, message=f"Disconnected {params.connection_id}."),
        summary=f"Disconnected Wrike connection {params.connection_id}."
    )

@chat.function(
    "audit_wrike_health",
    "Audit Wrike connectivity, user identity, and accessible folders.",
    action_type="read",
    chain_callable=True,
    data_model=HealthAuditResult
)
async def audit_wrike_health(ctx, params: AuditHealthParams) -> ActionResult:
    """Audit health of Wrike connection."""
    try:
        client = await resolve_client(ctx, params.connection_id)
        user = await client.get_user()
        folders = await client.list_folders()
        name = f"{user.get('firstName', '')} {user.get('lastName', '')}".strip() or "Authenticated User"
        return ActionResult.success(
            HealthAuditResult(
                status="healthy",
                user=name,
                folders_count=len(folders),
                summary=f"Wrike account healthy for {name} ({len(folders)} accessible folders)."
            ),
            summary=f"Wrike connection healthy for {name}."
        )
    except Exception as e:
        return ActionResult.error(f"Health audit failed: {e}")
