# Automation and the labor share (Prettner): code written from the paper

The report is [../IMPROVEMENT-REPORT.md](../IMPROVEMENT-REPORT.md).

- `code/labor_share.py`: equation (9) of the paper, the conversion of the robot share of capital P/(K+P) into P/(L+P) through K/(L+P), and the Solow steady state of K/(L+P) before automation.
- `code/run_all.py`: reads the two World Bank series, computes the saving rate and population growth for the years in `code/settings.json`, and the decline of the labor share for each route of the switch `kappa_route`. Writes `out/results.txt` and `out/results.json`, then runs `test/checks.py`.
- `code/settings.json`: every value, with its place in the paper; the switch `kappa_route` (given, solow_pre, solow_sm) and `kappa_given`.
- `test/targets.json`, `test/checks.py`: the printed numbers and the comparison with them (`out/checks.txt`). Printed targets are kept out of `code/`.
- `test/test_chain.py`: worked cases and planted errors that must be caught.
- `out/choices.tsv`: every choice the paper leaves open, with its place in the paper.
- `log/frozen.txt`: the note written before any result.

    python3 code/run_all.py inputs
    python3 test/test_chain.py inputs
