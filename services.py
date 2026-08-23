from database import (
    create_ticket,
    get_all_tickets,
    update_ticket_status,
    assign_ticket
)


VALID_PRIORITIES = {"Low", "Medium", "High", "Critical"}

VALID_STATUSES = {
    "Open",
    "In Progress",
    "Resolved",
    "Closed"
}


class TicketService:

    @staticmethod
    def create(customer_name, issue, priority):

        if not customer_name.strip():
            raise ValueError("Customer name cannot be empty.")

        if not issue.strip():
            raise ValueError("Issue cannot be empty.")

        priority = priority.capitalize()

        if priority not in VALID_PRIORITIES:
            raise ValueError(
                "Priority must be Low, Medium, High or Critical."
            )

        return create_ticket(
            customer_name.strip(),
            issue.strip(),
            priority
        )

    @staticmethod
    def get_tickets():
        return get_all_tickets()

    @staticmethod
    def change_status(ticket_id, status):

        if status not in VALID_STATUSES:
            raise ValueError("Invalid ticket status.")

        updated = update_ticket_status(ticket_id, status)

        if updated == 0:
            raise ValueError("Ticket not found.")

    @staticmethod
    def assign(ticket_id, agent):

        if not agent.strip():
            raise ValueError("Agent name cannot be empty.")

        updated = assign_ticket(ticket_id, agent.strip())

        if updated == 0:
            raise ValueError("Ticket not found.")