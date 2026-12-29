"""Formula tests and planted errors. python3 test/test_chain.py <inputs folder>"""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(here), "code"))
import labor_share as ls

inp = sys.argv[1]
fails = 0
def check(name, cond):
    global fails
    print(("ok   " if cond else "FAIL ") + name)
    fails += 0 if cond else 1

# Formula tests (worked by hand in log/frozen.txt)
check("theta = 0 gives no decline", ls.decline_points(0.3, 0.0, 5.0) == 0.0)
check("worked case theta 0.0225, kappa 1: P/(L+P) = 0.023018", abs(ls.robot_labor_share(0.0225, 1.0) - 0.023018) < 1e-6)
check("worked case: decline 1.6113 points", abs(ls.decline_points(0.3, 0.0225, 1.0) - 1.6113) < 1e-4)
check("Solow kappa: s/(n+delta) = 1 gives 1", abs(ls.kappa_solow(0.049, 0.009, 0.04, 0.3) - 1.0) < 1e-12)

# n from WDI must round to the printed 0.009 (a data step checked on a printed value)
pop, _ = ls.read_wdi(os.path.join(inp, "wdi_USA_SP.POP.GROW.json"), 2000, 2013)
n = ls.geometric_growth(pop)
ok_n = lambda v: abs(v - 0.009) <= 0.04 * 0.009 and round(v, 3) == 0.009
check("n from WDI matches the printed 0.009", ok_n(n))
# Added at the second check: the window in settings.json drives s and n; a wrong window must fail here too
import json
y0, y1 = json.load(open(os.path.join(os.path.dirname(here), "code", "settings.json")))["years"]["value"]
pop_set, _ = ls.read_wdi(os.path.join(inp, "wdi_USA_SP.POP.GROW.json"), y0, y1)
check(f"settings window {y0}-{y1}: n from WDI matches the printed 0.009", ok_n(ls.geometric_growth(pop_set)))
# Added at the second check: the Solow exponent, worked case s = 0.2, n = 0.009, delta = 0.04, alpha = 0.3:
# (0.2/0.049)^(1/0.7) = exp(ln(4.08163)/0.7) = exp(1.40650/0.7) = 7.45796
check("Solow kappa worked case: 7.45796", abs(ls.kappa_solow(0.2, 0.009, 0.04, 0.3) - 7.45796) < 1e-4)

# Planted errors: each must be caught
def planted(name, caught):
    check("planted error caught: " + name, caught)

import types
def formula_ok(mod):
    return (abs(mod.decline_points(0.3, 0.0225, 1.0) - 1.6113) < 1e-4
            and abs(mod.robot_labor_share(0.0225, 1.0) - 0.023018) < 1e-6)
check("formula tests pass on the real code", formula_ok(ls))
# 1. robot share of capital read as robot share of labor (P/(L+P) = theta): a mutated copy of the code
m1 = types.SimpleNamespace(robot_labor_share=lambda th, k: th, decline_points=lambda a, th, k: 100 * (1 - a) * th)
planted("theta used as P/(L+P)", not formula_ok(m1))
# 2. alpha in place of 1 - alpha in equation (9)
m2 = types.SimpleNamespace(robot_labor_share=ls.robot_labor_share, decline_points=lambda a, th, k: 100 * a * ls.robot_labor_share(th, k))
planted("alpha in place of 1 - alpha", not formula_ok(m2))
# 3. population growth in percent not divided by 100
vals = [pop[y] for y in sorted(pop)]
prod = 1.0
for v in vals:
    prod *= 1 + v
wrong3 = prod ** (1 / len(vals)) - 1
planted("population growth not divided by 100 fails the n check", not ok_n(wrong3))
# 4. a wrong year window (1960-2013) for n fails the n check
pop_all, _ = ls.read_wdi(os.path.join(inp, "wdi_USA_SP.POP.GROW.json"), 1961, 2013)
planted("years 1961-2013 for n fail the n check", not ok_n(ls.geometric_growth(pop_all)))

print(f"{fails} failure(s)")
sys.exit(1 if fails else 0)
