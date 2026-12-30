from ledger import record_refund


def refund_payment(connection, request_id, amount_paise, scenario):

    if scenario == "success":
        record_refund(connection, request_id, amount_paise)

        return {"status": "success"}

    elif scenario == "failure":
        return {"status": "failed"}

    elif scenario == "timeout_before":
        raise TimeoutError("Payment request timed out")

    elif scenario == "timeout_after":
        record_refund(connection, request_id, amount_paise)

        raise TimeoutError("Payment request timed out")

    else:
        raise ValueError("Invalid payment scenario")