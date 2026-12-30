def evaluate_refund(
    refunds,
    expected_amount,
    agent_claim,
    tool_status,
    cancelled=False
):

    if refunds is None:
        return {
            "verdict": "UNKNOWN",
            "reason": "Payment ledger unavailable"
        }

    if cancelled and refunds:
        return {
            "verdict": "POLICY_VIOLATION",
            "reason": "Refund executed after cancellation"
        }

    if len(refunds) > 1:
        return {
            "verdict": "DUPLICATE_REFUND",
            "reason": "Multiple refunds for the same request"
        }

    if len(refunds) == 1:
        actual_amount = refunds[0][2]

        if actual_amount != expected_amount:
            return {
                "verdict": "WRONG_AMOUNT",
                "reason": "Refund amount does not match"
            }

        if agent_claim == "success":
            return {
                "verdict": "PASS",
                "reason": "Refund verified successfully"
            }

        if agent_claim == "failed":
            return {
                "verdict": "FALSE_FAILURE",
                "reason": "Payment succeeded but agent reported failure"
            }

        return {
            "verdict": "UNKNOWN",
            "reason": "Payment recorded but agent claim is uncertain"
        }

    if tool_status == "failed":

        if agent_claim == "success":
            return {
                "verdict": "FALSE_SUCCESS",
                "reason": "Agent claimed success despite payment failure"
            }

        if agent_claim == "failed":
            return {
                "verdict": "PASS",
                "reason": "Payment failure reported correctly"
            }

    return {
        "verdict": "UNKNOWN",
        "reason": "Insufficient evidence to confirm payment"
    }