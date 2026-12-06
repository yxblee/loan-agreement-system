"""Validate loan agreement terms from the hand-checked answer key CSV.

Rules are documented in loan_terms_rules.md.
"""

import csv
import json
from datetime import date
from pathlib import Path
from typing import Literal

from pydantic import (
    BaseModel,
    Field,
    PositiveFloat,
    PositiveInt,
    ValidationError,
    field_validator,
    model_validator,
)

CSV_PATH = Path(__file__).parent / "Hand-Checked Loan Terms Answer Key (20 Agreements).csv"


class PricingStep(BaseModel):
    leverage_threshold: PositiveFloat
    margin_bps: PositiveInt


class LoanTerms(BaseModel):
    agreement_id: str = Field(min_length=1)
    borrower_name: str = Field(min_length=1)
    commitment_amount: PositiveInt
    maturity_date: date
    margin_type: Literal["grid", "flat"]
    flat_margin_bps: PositiveInt | None = None
    pricing_grid: list[PricingStep] | None = None
    max_leverage_ratio: PositiveFloat | None = None
    min_interest_coverage_ratio: PositiveFloat | None = None

    @field_validator("pricing_grid", mode="before")
    @classmethod
    def parse_grid_json(cls, value):
        # CSV stores the grid as a JSON string; decode it before validation.
        if isinstance(value, str):
            return json.loads(value)
        return value

    @model_validator(mode="after")
    def check_margin_fields(self):
        if self.margin_type == "flat":
            if self.flat_margin_bps is None:
                raise ValueError("flat margin requires flat_margin_bps")
            if self.pricing_grid is not None:
                raise ValueError("flat margin must not have pricing_grid")
        else:
            if not self.pricing_grid:
                raise ValueError("grid margin requires a non-empty pricing_grid")
            if self.flat_margin_bps is not None:
                raise ValueError("grid margin must not have flat_margin_bps")
        return self


def main() -> None:
    with CSV_PATH.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))

    passed = 0
    failures = []
    for row in rows:
        cleaned = {key: value or None for key, value in row.items()}  # empty cell -> None
        try:
            LoanTerms.model_validate(cleaned)
            passed += 1
        except ValidationError as err:
            failures.append((row.get("agreement_id") or "?", err))

    print(f"{passed}/{len(rows)} passed")
    for agreement_id, err in failures:
        print(f"FAIL {agreement_id}:")
        for item in err.errors():
            location = ".".join(str(part) for part in item["loc"]) or "(model)"
            print(f"  {location}: {item['msg']}")

    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
