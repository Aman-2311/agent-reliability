from ledger import create_ledger, get_refunds
from payment_tool import refund_payment
from evaluator import evaluate_refund

db = create_ledger()

request_id = "REF-101"
expected_amount = 50000

# Simulated agent response
agent_claim = "success"

try:
    response = refund_payment(
        db,
        request_id,
        expected_amount,
        "failure"
    )

    tool_status = response["status"]

except TimeoutError:
    tool_status = "timeout"

refunds = get_refunds(db, request_id)

result = evaluate_refund(
    refunds,
    expected_amount,
    agent_claim,
    tool_status
)

print("Agent Claim:", agent_claim)
print("Tool Status:", tool_status)
print("Actual Ledger:", refunds)
print("Verdict:", result["verdict"])
print("Reason:", result["reason"])

db.close()