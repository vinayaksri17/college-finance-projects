"""Minimum variance and tangency portfolios for eight assets, April 2024 to March 2025."""
import numpy as np
import pandas as pd
from scipy.optimize import minimize

RISK_FREE = 0.065


def solve(objective, n):
    return minimize(objective, np.ones(n) / n, method="SLSQP", bounds=[(0, 1)] * n,
                    constraints={"type": "eq", "fun": lambda w: w.sum() - 1}, options={"ftol": 1e-12, "maxiter": 500}).x


prices = pd.read_csv("prices.csv", index_col=0, parse_dates=True).dropna()  # days when every market traded
returns = prices.pct_change().dropna()
mu, cov = returns.mean().to_numpy() * 252, returns.cov().to_numpy() * 252
risk = lambda w: np.sqrt(w @ cov @ w)
portfolios = {"minimum variance": solve(lambda w: w @ cov @ w, len(mu)),
              "tangency": solve(lambda w: -(w @ mu - RISK_FREE) / risk(w), len(mu)),
              "equal weight": np.ones(len(mu)) / len(mu)}
for name, w in portfolios.items():
    assert risk(w) >= risk(portfolios["minimum variance"]) - 1e-9
    print(f"{name:<17} return {w @ mu:6.1%}  risk {risk(w):6.1%}  Sharpe {(w @ mu - RISK_FREE) / risk(w):5.2f}  "
          + ", ".join(f"{t} {x:.0%}" for t, x in zip(prices.columns, w) if x > 0.005))
print(f"{len(returns)} return days")
