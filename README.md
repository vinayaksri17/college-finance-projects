# College Finance Projects

Coursework from BITS Pilani, Goa Campus (2025 and 2026), uploaded in December 2026.

| Folder | What it covers | Work |
|---|---|---|
| `hul-ratio-analysis` | Ten financial ratios for Hindustan Unilever, 2022-23 against 2023-24, with a five-year trend | Group of three, with Ayushmaan Singh and Kaustubh Harit |
| `efficient-frontier` | Minimum variance and tangency portfolios across eight assets: five Indian shares, silver, coffee and Bitcoin | Group coursework; the code here is a later rewrite |
| `option-selling-simulation` | Short strangle, iron condor and bull put spread over 35 monthly trades | Academic report |

## Notes

- **Efficient frontier:** the original spreadsheet matched some tickers to the wrong weights. `frontier.py` recomputes the portfolios from the same prices. The minimum variance portfolio has 10.9% risk, 20% lower than equal weighting (13.7%). These are in-sample results for one year.
- **Option selling:** the index path and volatility are **simulated**, as the report explains, so the returns are not market results. See [nifty-options-backtest](https://github.com/vinayaksri17/nifty-options-backtest) for the same strategies on real index data.
