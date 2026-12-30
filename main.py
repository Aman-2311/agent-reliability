from ledger import create_ledger, get_refunds
from payment_tool import refund_payment

db = create_ledger()

try:
    response = refund_payment(
        db,
        "REF-101",
        50000,
        "timeout_after"
    )

    print("API Response:", response)

except TimeoutError as error:
    print("API Error:", error)

print("Actual Ledger:", get_refunds(db, "REF-101"))

db.close()