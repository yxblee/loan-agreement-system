"""Smoke test: Pydantic validates and rejects bad input."""

from pydantic import BaseModel, ValidationError


class Loan(BaseModel):
    borrower: str
    amount: float


def main() -> None:
    loan = Loan(borrower="Ada", amount="1000.5")
    assert loan.amount == 1000.5

    try:
        Loan(borrower="Ada", amount="not a number")
    except ValidationError:
        pass
    else:
        raise AssertionError("bad amount was accepted")

    print("pydantic check ok")


if __name__ == "__main__":
    main()
