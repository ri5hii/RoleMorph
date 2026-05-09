from __future__ import annotations

from pathlib import Path

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.core.config import loadPlantConfig
from app.topology.models import TopologySnapshot
from app.websocket.manager import WebSocketManager
from app.websocket.schemas import TopologySnapshotMessage

router = APIRouter()
SocketManager = WebSocketManager()


@router.websocket("/ws/live")
async def websocketLive(websocket: WebSocket):
    await SocketManager.connect(websocket)
    plant = loadPlantConfig(
        Path(__file__).resolve().parents[2] / "config" / "plant.json"
    )
    try:
        snapshot = TopologySnapshot(
            plantId=plant.plant_id,
            roles=plant.roles,
            nodes=plant.topology.nodes,
            edges=plant.topology.edges,
        )
        msg = TopologySnapshotMessage(
            type="topology_snapshot",
            data=snapshot,
        )
        await websocket.send_json(msg.model_dump(by_alias=True))
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        await SocketManager.disconnect(websocket)
