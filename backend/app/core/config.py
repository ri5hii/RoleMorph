from __future__ import annotations

import json
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from app.topology.models import TopologyNode, TopologyEdge
class TopologyConfig(BaseModel):
    nodes: list[TopologyNode]
    edges: list[TopologyEdge]

    model_config = ConfigDict(extra="forbid")

class PlantConfig(BaseModel):
    plant_id: str = Field(alias="plantId")
    roles: list[str]
    scenario: ScenarioConfig
    topology: TopologyConfig
    signals: list[SignalDef]

    model_config = ConfigDict(extra="forbid")

class ScenarioConfig(BaseModel):
    id: str
    tick_seconds: float = Field(alias="tickSeconds")
    deterministic_seed: int = Field(alias="deterministicSeed")

    model_config = ConfigDict(extra="forbid")

class SignalDef(BaseModel):
    device_id: str = Field(alias="deviceId")
    key: str
    unit: str

    model_config = ConfigDict(extra="forbid")

def loadPlantConfig(path: Path) -> PlantConfig:
    raw = json.loads(path.read_text(encoding="utf-8"))
    return PlantConfig.model_validate(raw)
