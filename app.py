from database import initialize_database
from services import TicketService


def display_tickets(tickets):

    if not tickets:
        print("\nNo tickets found.")
        return

    print("\n" + "=" * 90)
    print(
        f"{'ID':<5}"
        f"{'Customer':<18}"
        f"{'Priority':<12}"
        f"{'Status':<15}"
        f"{'Agent':<15}"
        f"Issue"
    )
    print("=" * 90)

    for ticket in tickets:
        ticket_id, customer, issue, priority, status, agent = ticket

        print(
            f"{ticket_id:<5}"
            f"{customer[:16]:<18}"
            f"{priority:<12}"
            f"{status:<15}"
            f"{agent[:13]:<15}"
            f"{issue[:30]}"
        )

    print("=" * 90)


def main():

    initialize_database()

    while True:

        print("""
=========================================
   CUSTOMER SUPPORT TICKET SYSTEM
=========================================

1. Create Ticket
2. View Tickets
3. Update Ticket Status
4. Assign Ticket
5. Exit
""")

        choice = input("Choose an option: ").strip()

        try:

            if choice == "1":

                customer = input("Customer name: ")
                issue = input("Issue: ")
                priority = input(
                    "Priority (Low/Medium/High/Critical): "
                )

                ticket_id = TicketService.create(
                    customer,
                    issue,
                    priority
                )

                print(f"\nTicket #{ticket_id} created successfully.")

            elif choice == "2":

                tickets = TicketService.get_tickets()
                display_tickets(tickets)

            elif choice == "3":

                ticket_id = int(input("Ticket ID: "))

                print("""
1. Open
2. In Progress
3. Resolved
4. Closed
""")

                status_choice = input("Choose status: ")

                statuses = {
                    "1": "Open",
                    "2": "In Progress",
                    "3": "Resolved",
                    "4": "Closed"
                }

                if status_choice not in statuses:
                    raise ValueError("Invalid status.")

                TicketService.change_status(
                    ticket_id,
                    statuses[status_choice]
                )

                print("\nTicket status updated.")

            elif choice == "4":

                ticket_id = int(input("Ticket ID: "))
                agent = input("Agent name: ")

                TicketService.assign(ticket_id, agent)

                print("\nTicket assigned successfully.")

            elif choice == "5":

                print("\nThank you for using the system!")
                break

            else:

                print("\nInvalid option.")

        except ValueError as error:

            print(f"\nError: {error}")


if __name__ == "__main__":
    main()