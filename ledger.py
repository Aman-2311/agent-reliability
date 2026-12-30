import sqlite3

def create_ledger():
    connection = sqlite3.connect(":memory:")

    connection.execute("""
        CREATE TABLE refunds (
            transaction_id INTEGER PRIMARY KEY,
            request_id TEXT NOT NULL,
            amount_paise INTEGER NOT NULL
        )
    """)

    return connection


def record_refund(connection, request_id, amount_paise):
    connection.execute(
        """
        INSERT INTO refunds (request_id, amount_paise)
        VALUES (?, ?)
        """,
        (request_id, amount_paise)
    )

    connection.commit()


def get_refunds(connection, request_id):
    cursor = connection.execute(
        """
        SELECT transaction_id, request_id, amount_paise
        FROM refunds
        WHERE request_id = ?
        ORDER BY transaction_id
        """,
        (request_id,)
    )
    return cursor.fetchall()
