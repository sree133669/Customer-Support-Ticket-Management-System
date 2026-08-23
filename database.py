import sqlite3

DB_NAME = "tickets.db"


def get_connection():
    return sqlite3.connect(DB_NAME)


def initialize_database():
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT NOT NULL,
            issue TEXT NOT NULL,
            priority TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'Open',
            assigned_to TEXT DEFAULT 'Unassigned'
        )
    """)

    connection.commit()
    connection.close()


def create_ticket(customer_name, issue, priority):
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO tickets
        (customer_name, issue, priority)
        VALUES (?, ?, ?)
    """, (customer_name, issue, priority))

    ticket_id = cursor.lastrowid

    connection.commit()
    connection.close()

    return ticket_id


def get_all_tickets():
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, customer_name, issue, priority, status, assigned_to
        FROM tickets
        ORDER BY id DESC
    """)

    tickets = cursor.fetchall()

    connection.close()

    return tickets


def update_ticket_status(ticket_id, status):
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tickets
        SET status = ?
        WHERE id = ?
    """, (status, ticket_id))

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated


def assign_ticket(ticket_id, agent):
    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        UPDATE tickets
        SET assigned_to = ?
        WHERE id = ?
    """, (agent, ticket_id))

    connection.commit()

    updated = cursor.rowcount

    connection.close()

    return updated