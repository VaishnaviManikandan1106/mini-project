# Test Log

Run each test and mark the actual result. Do not mark PASS until you have tested it.

| # | Test input / action | Expected result | Result |
|---|---|---|---|
| 1 | Open app with sample CSV | Dashboard loads | NOT RUN |
| 2 | Upload valid CSV with required columns | Preview and metrics appear | NOT RUN |
| 3 | Upload empty CSV | Clear error message | NOT RUN |
| 4 | Upload CSV missing `campaign` | Missing-column error | NOT RUN |
| 5 | Upload CSV with invalid amount | Invalid rows safely excluded | NOT RUN |
| 6 | Upload CSV with invalid date | Invalid rows safely excluded | NOT RUN |
| 7 | Select first-time donor | Welcoming tone used | NOT RUN |
| 8 | Select repeat donor | Relationship-focused tone used | NOT RUN |
| 9 | Large corporate donation | Exact amount shown; no impact figures invented | NOT RUN |
| 10 | Donation with missing campaign | Unspecified campaign handled safely | NOT RUN |

## Prompt improvement
Original prompt: Do not invent impact figures.
Change made: Explicitly instructed the model not to include digits or numeric claims; Python inserts the exact amount and campaign.
Re-test: Update with observed result after testing.
