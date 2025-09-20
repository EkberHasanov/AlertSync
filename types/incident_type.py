from typing import TypedDict, List
from alert_type import AlertType


class IncidentType(TypedDict):
    incident_id: str
    ticket_id: str
    root_cause: str
    alerts: List[AlertType]