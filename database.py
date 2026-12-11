
import sqlite3
import os
import uuid

DB_NAME = "data/tickets.db"


def get_connection():
    os.makedirs("data", exist_ok=True)
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id TEXT,
                message TEXT NOT NULL,
                category TEXT,
                priority TEXT,
                sentiment TEXT,
                team TEXT,
                reply TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)


def save_ticket(ticket):
    ticket_id = ticket.get("ticket_id")

    if not ticket_id or ticket_id == "AUTO":
        ticket_id = f"TKT-{uuid.uuid4().hex[:8].upper()}"

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO tickets
            (ticket_id, message, category, priority,
             sentiment, team, reply)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            ticket_id,
            ticket["message"],
            ticket["category"],
            ticket["priority"],
            ticket["sentiment"],
            ticket["team"],
            ticket["reply"]
        ))

        return {
            "id": cursor.lastrowid,
            "ticket_id": ticket_id
        }


def get_all_tickets():
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT * FROM tickets ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]


def update_reply(ticket_id, reply):
    with get_connection() as conn:
        cursor = conn.execute("""
            UPDATE tickets
            SET reply = ?
            WHERE ticket_id = ?
        """, (reply, ticket_id))

        return cursor.rowcount > 0


def get_category_counts():
    categories = [
        "Billing",
        "Bug Report",
        "Account",
        "Security",
        "Other"
    ]

    with get_connection() as conn:
        rows = conn.execute("""
            SELECT category, COUNT(*) AS count
            FROM tickets
            GROUP BY category
        """).fetchall()

        counts = {row["category"]: row["count"] for row in rows}

    return {
        category: counts.get(category, 0)
        for category in categories
    }
