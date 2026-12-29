"""Equation (9) of the paper and the routes for the unprinted capital-to-labor ratio."""
import json


def read_wdi(path, y0, y1):
    """Annual values of one World Bank WDI series (API JSON file) for years y0..y1, as {year: value}."""
    with open(path) as f:
        meta, rows = json.load(f)
    out = {int(r["date"]): r["value"] for r in rows if y0 <= int(r["date"]) <= y1}
    missing = [y for y in range(y0, y1 + 1) if out.get(y) is None]
    if missing:
        raise SystemExit(f"STOP: {path} lacks years {missing}")
    return out, meta.get("lastupdated")


def geometric_growth(pct_by_year):
    """Geometric average of annual growth rates given in percent."""
    vals = [pct_by_year[y] for y in sorted(pct_by_year)]
    prod = 1.0
    for v in vals:
        prod *= 1 + v / 100.0
    return prod ** (1 / len(vals)) - 1


def mean_rate(pct_by_year):
    vals = [pct_by_year[y] for y in sorted(pct_by_year)]
    return sum(vals) / len(vals) / 100.0


def kappa_solow(s, n, delta, alpha):
    """K/(L+P) at the steady state of the Solow model in the paper's units (A = 1): (s/(n+delta))^(1/(1-alpha))."""
    return (s / (n + delta)) ** (1 / (1 - alpha))


def robot_labor_share(theta, kappa):
    """P/(L+P) from theta = P/(K+P) and kappa = K/(L+P)."""
    return theta / (1 - theta) * kappa


def decline_points(alpha, theta, kappa):
    """Fall of the labor share in percentage points, equation (9), from P = 0 to the given theta."""
    return 100 * (1 - alpha) * robot_labor_share(theta, kappa)
