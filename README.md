# Concentration Risk Audit

Verification of a published concentration claim using SEC filings, and design of a risk-budgeted portfolio allocation.

## Summary

Marketing material for an equity fund asserted that a small group of mega-cap stocks represents a large share of index market capitalization but a much smaller share of forward earnings, implying a significant valuation premium. This project tests that assertion against regulatory filings, quantifies the resulting concentration risk, and sizes a proportionate portfolio response.

## Methodology

- Compared the assertion and related public claims with SEC annual, quarterly and current reports
- Derived index concentration independently from SEC N-PORT holdings, using the Herfindahl-Hirschman Index (HHI) and the effective number of holdings
- Tested the portfolio against a single-issuer diversification limit and under stress scenarios
- Determined an allocation range bounded below by the minimum size needed to meet the limit and above by the available tracking-error budget
  
## Reproducibility

The analysis uses public SEC EDGAR N-PORT filings. The script in `scripts/` parses holdings and computes concentration metrics.

## Key Findings

| Area | Finding |
|---|---|
| Accuracy of the claim | The published labels appear to be transposed; the stated earnings share is consistent with a revenue share |
| Primary risk | Diversification: aggregate weight of the largest issuers exceeds the policy limit |
| Index concentration | The effective number of holdings is a small fraction of the constituent count |

## Recommendation

Allocate a modest portion of the portfolio to a custom sleeve that excludes the mega-cap group. The selected size lies inside the feasible range and uses only part of the tracking-error budget.

## Limitations

- Some sources report current values and cannot confirm values on the snapshot date
- Comparable growth forecasts for the remaining constituents were not available, so conclusions on valuation are conditional
- Tracking error for the custom sleeve is estimated and has not been backtested

---

*For educational purposes only. Not investment advice.*
