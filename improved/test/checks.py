"""Compare results.json with the numbers the paper prints. python3 test/checks.py <out folder>"""
import json, os, sys
out = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(here, "targets.json")))
R = json.load(open(os.path.join(out, "results.json")))


def match(ours, target, digits):
    band = abs(ours - target) <= 0.04 * abs(target) and (ours > 0) == (target > 0)
    return band and round(ours, digits) == round(target, digits)


y0, y1 = R["years"]
rows = [(f"n: WDI geometric average {y0}-{y1} vs printed", R["n_wdi"], T["n"])]
rows.append((f"MAIN: labor share decline in points, route {R['main_route']}, vs printed", R["decline"][R["main_route"]], T["decline_points"]))
for r, v in R["decline"].items():
    if r != R["main_route"]:
        rows.append((f"side: labor share decline in points, route {r}, vs printed", v, T["decline_points"]))
lines = [f"{n}: ours {o:.4f}, paper {t['value']} ({t['place']}): {'passed' if match(o, t['value'], t['digits']) else 'failed'}" for n, o, t in rows]
a, th = R["alpha"], R["theta"]
kb = T["decline_points"]["value"] / (100 * (1 - a)) * (1 - th) / th
lines.append(f"DIAGNOSTIC ONLY, backward-solved, never a setting: K/(L+P) that would give the printed decline = {kb:.3f}; main route gives {R['kappa'][R['main_route']]:.3f}")
open(os.path.join(out, "checks.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
