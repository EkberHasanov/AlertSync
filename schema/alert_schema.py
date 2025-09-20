from dataclasses import dataclass
from typing import List

from types.alert_type import AlertType

alert_features: AlertType = {
    # Core identifiers
    'host_name': 'boxhill-server-akerbp-prod',
    'client': 'akerbp',  # Extract from host
    'application': 'boxhill-server',  # Extract from host
    'service_check': 'check_container_logs',
    
    # Error content
    'error_level': 'FATAL',  # ERROR/WARNING/FATAL
    'error_message': 'terminating connection due to idle-session timeout',
    
    # Temporal features
    'timestamp': '1234567890',
    'duration': '300',  # seconds
    'frequency': '5',    
}


@dataclass
class Alert:
    # alert info
    host_name: str  # boxhill-server-akerbp-prod, ingenuity-application-lundin-dev and etc...
    client: str  # AkerBP, OKEA, Var Energi, Bluewater and etc...
    application: str  # Ingenuity, Boxhill, BSP, PTW, Logbook, KPI app, Confluence and etc...
    service_check: str  # check_container_logs, check_smartdash_stuck, check Eventscanner Bad events and etc...
    # error info
    error_level: str  # ERROR, WARNING, UNKNOWN and etc...
    error_message: str  # "terminating connection due to idle-session timeout" and etc... (mainly Naemon plugin output)
    # time info
    timestamp: int  # 1234567890
    duration: int  # with seconds
    frequency: int  # How frequently this alert comes and goes
    # acknowledgement info
    acknowledge_comments: List[str]  # FD ticket ID, JIRA ticket ID, comment from someone...
