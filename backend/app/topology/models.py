from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

NodeType = Literal[
    "pump",
    "cooling_loop",
    "line",
    "valve",
    "motor",
    "hvac",
    "sensor",
    "unknown",
]

class TopologyNode(BaseModel):
    id: str
    type: NodeType = "unknown"
    label: str
    template_id: str | None = Field(default=None, alias="templateId")

    model_config = ConfigDict(extra="forbid")

class TopologyEdge(BaseModel):
    from_id: str = Field(alias="from")
    to_id: str = Field(alias="to")
    relation: str

    model_config = ConfigDict(extra="forbid")

class TopologySnapshot(BaseModel):
    plant_id: str = Field(alias="plantId")
    roles: list[str]
    nodes: list[TopologyNode]
    edges: list[TopologyEdge]

    model_config = ConfigDict(extra="forbid")
