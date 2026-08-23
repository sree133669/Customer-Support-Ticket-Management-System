from dataclasses import dataclass


@dataclass
class Ticket:
    id: int
    customer_name: str
    issue: str
    priority: str
    status: str = "Open"
    assigned_to: str = "Unassigned"