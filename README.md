# Loan terms validation rules

Model: `LoanTerms` in `loan_terms.py`. Input: `Hand-Checked Loan Terms Answer Key (20 Agreements).csv`.
Run: `./.venv/bin/python loan_terms.py` (exit 1 if any row fails).

## Field rules

| Field | Rule | Choice made |
|---|---|---|
| `agreement_id` | non-empty string | Not in the spec. Added so failures can name the row. |
| `borrower_name` | non-empty string | Whitespace-only names are not rejected. |
| `commitment_amount` | positive whole number | Decimals fail. Numeric strings like `"750000000"` coerce. |
| `maturity_date` | valid date, ISO `YYYY-MM-DD` | Only format checked. Not compared to today's date. |
| `margin_type` | `"grid"` or `"flat"` | Anything else fails. |
| `flat_margin_bps` | positive whole number | Required when `margin_type` is `flat`. Must be empty for `grid`. |
| `pricing_grid` | non-empty list of steps | Required for `grid`. Must be empty for `flat`. |
| `max_leverage_ratio` | optional positive float | Empty cell = not provided. |
| `min_interest_coverage_ratio` | optional positive float | Empty cell = not provided. |

## Pricing grid steps

Each step needs:
- `leverage_threshold`: positive float
- `margin_bps`: positive whole number

The CSV stores the grid as a JSON string. The model decodes it before validating. Malformed JSON fails as a validation error.

## Choices and gaps

- **Empty cells become `None`.** The loader treats any blank CSV cell as missing.
- **Unused columns are ignored.** `checked_by` and `checked_date` are not validated and not stored.
- **Not enforced:** grid thresholds in ascending order, margins increasing across steps, or the `99.00` top-tier sentinel. The spec did not ask for these.
- **Not enforced:** maturity dates in the past. Several answer-key rows already have maturity dates before the run date. Add a check if past maturities should fail.
- **Optional ratios are only checked when present.** Blank leverage or coverage fields pass.
