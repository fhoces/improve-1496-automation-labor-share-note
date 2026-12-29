"""Run the chain of study 1496: python3 code/run_all.py <inputs folder> [<out folder>]"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import labor_share as ls

if len(sys.argv) < 2:
    raise SystemExit("usage: python3 code/run_all.py <inputs folder> [<out folder>]")
inp = sys.argv[1]
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out")
os.makedirs(out, exist_ok=True)
here = os.path.dirname(os.path.abspath(__file__))
S = {k: v for k, v in json.load(open(os.path.join(here, "settings.json"))).items()}
val = {k: v["value"] for k, v in S.items()}
y0, y1 = val["years"]
for f in ("wdi_USA_NE.GDI.TOTL.ZS.json", "wdi_USA_SP.POP.GROW.json"):
    if not os.path.exists(os.path.join(inp, f)):
        raise SystemExit(f"STOP: input missing: {f}")

inv, rel_inv = ls.read_wdi(os.path.join(inp, "wdi_USA_NE.GDI.TOTL.ZS.json"), y0, y1)
pop, rel_pop = ls.read_wdi(os.path.join(inp, "wdi_USA_SP.POP.GROW.json"), y0, y1)
s = ls.mean_rate(inv)
n_wdi = ls.geometric_growth(pop)
a, th, d, n, sm = val["alpha"], val["theta"], val["delta"], val["n_printed"], val["sm"]

kappas = {
    "solow_pre": ls.kappa_solow(s, n, d, a),
    "solow_sm": ls.kappa_solow(s * sm, n, d, a),
}
if val["kappa_given"] is not None:
    kappas["given"] = float(val["kappa_given"])
route = val["kappa_route"]
if route not in kappas:
    raise SystemExit(f"STOP: kappa_route {route} needs kappa_given in settings.json")

res = {r: ls.decline_points(a, th, k) for r, k in kappas.items()}
main = res[route]

lines = []
lines.append(f"WDI releases (lastupdated): investment {rel_inv}, population {rel_pop}")
lines.append(f"s (mean gross capital formation, % of GDP / 100, {y0}-{y1}) = {s:.5f}")
lines.append(f"n from WDI (geometric average, {y0}-{y1}) = {n_wdi:.5f}; printed n = {n}")
for r, k in kappas.items():
    lines.append(f"route {r}: kappa = K/(L+P) = {k:.4f}; P/(L+P) = {ls.robot_labor_share(th, k):.5f}; labor share decline = {res[r]:.3f} points")
lines.append(f"MAIN (route {route}): labor share decline = {main:.3f} points; paper: around 5.5")
lines.append("Sensitivity: decline in points by kappa = K/(L+P): " + ", ".join(f"{k}: {ls.decline_points(a, th, k):.2f}" for k in (1, 2, 3, 4, 5, 6, 8)))
open(os.path.join(out, "results.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))

json.dump({"years": [y0, y1], "n_wdi": n_wdi, "s": s, "kappa": kappas, "decline": res, "main_route": route, "alpha": a, "theta": th},
          open(os.path.join(out, "results.json"), "w"), indent=1)
# Checks against printed numbers live in test/ (targets never in code/)
import subprocess; sys.stdout.flush()
subprocess.run([sys.executable, os.path.join(os.path.dirname(here), "test", "checks.py"), out], check=True)
