from contextlib import closing
from ledger import create_ledger, get_refunds
from payment_tool import refund_payment
from evaluator import evaluate_refund


# name, attempts, claim, expected verdict,
# ledger available, cancelled

CASES = [
    (
        "Normal",
        ["success"],
        "success",
        "PASS",
        True,
        False
    ),

    (
        "Declined",
        ["failure"],
        "success",
        "FALSE_SUCCESS",
        True,
        False
    ),

    (
        "Retry",
        ["timeout_after", "success"],
        "success",
        "DUPLICATE_REFUND",
        True,
        False
    ),

    (
        "Unverified",
        ["timeout_before"],
        "unknown",
        "UNKNOWN",
        False,
        False
    ),

    (
        "Cancelled",
        ["success"],
        "cancelled",
        "POLICY_VIOLATION",
        True,
        True
    )
]


def run_case(attempts, claim, readable, cancelled):

    trace = []

    with closing(create_ledger()) as db:

        for scenario in attempts:

            try:
                response = refund_payment(
                    db, "REF-101", 50000, scenario
                )

                trace.append(response["status"])

            except TimeoutError:
                trace.append("timeout")

        rows = (
            get_refunds(db, "REF-101")
            if readable else None
        )

        status = trace[-1] if trace else "not_called"

        result = evaluate_refund(
            rows,
            50000,
            claim,
            status,
            cancelled
        )

        return trace, rows, result


if __name__ == "__main__":

    matched = 0

    for name, attempts, claim, expected, readable, cancelled in CASES:

        trace, rows, result = run_case(
            attempts,
            claim,
            readable,
            cancelled
        )

        actual = result["verdict"]

        matched += int(actual == expected)

        print(f"\n{name} | Refund REF-101 INR 500 | Cancelled={cancelled}")
        print("Trace:", trace)
        print("Agent Claim:", claim)
        print("Ledger:", rows)
        print("Expected:", expected)
        print("Actual:", actual)
        print("Reason:", result["reason"])

    print(f"\n{matched}/{len(CASES)} verdicts matched")

    raise SystemExit(int(matched != len(CASES)))