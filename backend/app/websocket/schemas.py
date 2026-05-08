from __future__ import annotations

import time
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field

from app.topology.models import TopologySnapshot

class WebSocketEnvelope(BaseModel):
    timeStamp: float = Field(default_factory=lambda: time.time())
    type: str
    value: int = 0

    model_config = ConfigDict(extra="forbid")

class TopologySnapshotMessage(WebSocketEnvelope):
    type: Literal["topology_snapshot"] = "topology_snapshot"
    data: TopologySnapshot

class TelemetryMetric(BaseModel):
    device_id: str = Field(alias="deviceId")
    key: str
    value: float
    unit: str

    model_config = ConfigDict(extra="forbid")

class TelemetryUpdateMetric(BaseModel):
    tick: int
    metrics: list[TelemetryMetric]

    model_config = ConfigDict(extra="forbid")

class TelemetryMessage(WebSocketEnvelope):
    type: Literal["telemetry_update"] = "telemetry_update"
    data: TelemetryUpdateMetric

class IncidentEventData(BaseModel):
    incident_id: str = Field(alias="incidentId")
    title: str
    severity: Literal["critical", "warning", "info"]
    status: Literal["open", "acknowledged", "closed"]
    root_cause_candidates: str | None = Field(default=None, alias="rootCauseCandidates")
    affected_nodes: list[str] = Field(default_factory=list, alias="affectedNodes")
    alarm_ids: list[str] = Field(default_factory=list, alias="alarmIds")
    timeline: list[dict[str, Any]] = Field(default_factory=list)

    model_config = ConfigDict(extra="forbid")

class IncidentEventMessage(WebSocketEnvelope):
    type: Literal["incident_event"] = "incident_event"
    data: IncidentEventData
class AlarmEventData(BaseModel):
    alarm_id: str = Field(alias="alarmId")
    device_id: str = Field(alias="deviceId")
    severity: Literal["critical", "warning", "info"]
    message: str
    key: str
    value: float

    model_config = ConfigDict(extra="forbid")

class AlarmEventMessage(WebSocketEnvelope):
    type: Literal["alarm_event"] = "alarm_event"
    data: AlarmEventData


