from types.incident_type import IncidentType

incident: IncidentType = {
    'incident_id': 'INC-001',
    'ticket_id': 'TICKET-789',
    'root_cause': 'PostgreSQL pod is DOWN',
    'alerts': [
        {
            'host_name': 'boxhill-server-akerbp-prod',
            'client': 'akerbp',
            'application': 'boxhill',
            'service_check': 'check_container_logs',
            'error_level': 'critical',
            'duration': '3600',
            'frequency': '0',
            'error_message': 'FATAL: remaining connection slots are reserved',
            'timestamp': '2024-01-10 10:00:00'
        },
        {
            'host_name': 'ingenuity-application-akerbp-prod',
            'client': 'akerbp',
            'application': 'ingenuity_backend',
            'service_check': 'check_container_logs',
            'error_level': 'critical',
            'duration': '3600',
            'frequency': '0',
            'error_message': 'ERROR: timeout connecting to database',
            'timestamp': '2024-01-10 10:01:00'
        },
        {
            'host_name': 'boxhill-postgresql-akerbp-prod',
            'client': 'akerbp',
            'application': 'boxhill_postgresql',
            'service_check': 'PostgreSQL API',
            'error_level': 'error',
            'duration': '3600',
            'frequency': '0',
            'error_message': 'ERROR: connection refused',
            'timestamp': '2024-01-10 09:58:00'
        }
    ]
}