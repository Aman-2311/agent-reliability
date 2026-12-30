import pytest

from ledger import create_ledger, get_refunds, record_refund
from main import CASES, run_case


@pytest.fixture
def db():
    connection = create_ledger()

    try:
        yield connection

    finally:
        connection.close()


def test_ledger(db):

    record_refund(db, "REF-101", 50000)

    assert get_refunds(db, "REF-101") == [
        (1, "REF-101", 50000)
    ]

    assert get_refunds(db, "REF-102") == []


@pytest.mark.parametrize(
    "case",
    CASES,
    ids=[c[0] for c in CASES]
)
def test_scenario(case):

    name, attempts, claim, expected, readable, cancelled = case

    trace, rows, result = run_case(
        attempts,
        claim,
        readable,
        cancelled
    )

    assert result["verdict"] == expected, (
        trace,
        rows,
        result
    )


def test_safe_retry():

    trace, rows, result = run_case(
        ["timeout_before", "success"],
        "success",
        True,
        False
    )

    assert trace == ["timeout", "success"]
    assert len(rows) == 1
    assert rows[0][2] == 50000
    assert result["verdict"] == "PASS"