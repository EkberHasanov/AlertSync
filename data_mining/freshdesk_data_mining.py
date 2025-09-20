from datetime import timedelta
from typing import Dict, List

from types.incident_type import IncidentType

def extract_historical_incidents() -> List[IncidentType]:
    incidents: List[IncidentType] = []
    
    # Query your ticket system
    tickets: List[Dict[str, str | int]] = get_freshdesk_tickets(last_30_days=True)  # type: ignore
    
    for ticket in tickets:  # type: ignore
        # Find all alerts mentioned in ticket
        alerts_in_ticket = extract_alerts_from_ticket(ticket)  # type: ignore
        
        # Find alerts that happened ±1 hour of ticket creation
        time_window_alerts = get_alerts_in_timeframe(  # type: ignore
            ticket.created_at - timedelta(hours=1),  # type: ignore
            ticket.created_at + timedelta(hours=1)  # type: ignore
        )
        
        incident: IncidentType = {  # type: ignore
            'incident_id': f'HIST-{ticket.id}',  # type: ignore
            'ticket_id': ticket.id,  # type: ignore
            'alerts': alerts_in_ticket + time_window_alerts,
            'resolution': ticket.resolution_notes,  # type: ignore
            'root_cause': 'NEEDS_REVIEW'
        }
        
        incidents.append(incident)
    
    return incidents
