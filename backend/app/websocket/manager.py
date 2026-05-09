from __future__ import annotations

import asyncio
from typing import Set

from fastapi import WebSocket

class WebSocketManager:
    def __init__(self):
        self.connections: Set[WebSocket] = set()
        self.lock = asyncio.Lock()

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        async with self.lock:
            self.connections.add(websocket)

    async def disconnect(self, websocket: WebSocket):
        async with self.lock:
            self.connections.discard(websocket)

    async def broadcast(self, message: dict):
        async with self.lock:
            connections = list(self.connections)
        for connection in connections:
            await connection.send_json(message)
