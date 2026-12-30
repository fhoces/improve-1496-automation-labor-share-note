# Improvement report: automation and the labor share in a Solow model

| | |
|---|---|
| Study | A Note on the Implications of Automation for Economic Growth and the Labor Share |
| Authors | Klaus Prettner, 2019 (Macroeconomic Dynamics); discussion paper version 2016 |
| Version used | The implications of automation for economic growth and the labor share, Hohenheim Discussion Papers in Business, Economics and Social Sciences 18-2016, https://hdl.handle.net/10419/147306. The journal note of 2019 could not be opened. |
| Census score before | 2 of 6: model stated in full with no materials; the step from the cited robot share to the labor share decline rests on a ratio whose value is not printed |
| Census score after | 4 of 6: the chain runs from public World Bank data and inputs as printed, with our choice for the one unstated parameter, and the main number misses (13.15 points against 5.5); mark "our code; inputs as printed; WDI saving rate; our choice for the unstated capital ratio" |
| Date | 28 December 2026 |
| Done by | Claude Opus 5.5 (build and second check), under the census project's improvement protocol |
| Cost | 3.37 dollars at API list prices: 1.42 for the searches, the code and its checks and 1.95 for the second check and this repository |

## 1. Summary
The paper finds that automation implies a fall of the labor share of around 5.5 percentage points since the early 1970s (Section 3, page 7), from equation (9) and a robot share of the capital stock of 2.25 percent in 2007. Going from that share to equation (9) needs the ratio of traditional capital to labor in the model's units, which the paper does not print or derive. This repository codes the step with that ratio as a switch, fills it by one stated route from the paper's own model and its cited data source, and shows how the result depends on it; the printed 5.5 is not reproduced. The new score is 4: the chain runs from public data and printed inputs and misses, as for other studies where an unstated parameter was filled by a choice of ours. The builder had proposed 4, reading the unstated ratio as a missing step; the census project applies its earlier rulings for such cases.

## 2. What the authors published
No code or data. The discussion paper and the journal note state the model and the parameter values. Searched on 28 December 2026: GitHub repositories by title and author (nothing), DataCite (nothing), Crossref and OpenAlex records of the journal note (no supplement, no open copy), the author's university research portal (refused the script; not opened). The journal's page of the note offers no supplementary material.

## 3. What was improved
Folder `code/`: equation (9) of the paper, labor share = (1 - alpha) L / (L + P), with the robot share of capital P / (K + P) turned into P / (L + P) through the ratio K / (L + P). That ratio is a named switch in `code/settings.json` with three options: a value supplied by the user; the steady state of the standard Solow model before automation, (s / (n + delta))^(1 / (1 - alpha)), the main run; and the same with the share of investment in traditional capital (0.7). The savings rate s is the mean US gross capital formation rate 2000 to 2013 from the World Bank's World Development Indicators, the source the paper cites; the population growth rate is computed from the same source and checked against the printed 0.009. Every other value is the paper's printed value. The run also prints the decline for a range of values of the ratio.

## 4. How it was checked
- US population growth, geometric average 2000 to 2013 from the World Development Indicators: 0.00905 against the printed 0.009. Passed.
- Labor share decline, main route: 13.15 points against the printed 5.5. Failed (a miss).
- Labor share decline, side route with investment split 0.7: 7.90 points against 5.5. Failed (a miss).
- Formula tests on worked cases, and four planted errors (the robot share of capital read as a share of labor, alpha in place of 1 - alpha, population growth not divided by 100, wrong years), each caught.
- The whole run repeated from a clean copy gives identical outputs.
- Second check by a new agent: its own code, written from the paper and the frozen note before it opened ours, gives 13.153 points, the same. It fetched the two World Bank series again from the same addresses: the files are byte-identical. It planted three errors in copies of the code: a wrong term in equation (9) was caught; a wrong exponent in the steady-state ratio and a wrong year window in the settings were not caught by the tests at first (the second was flagged only in the checks file). Two tests were added (a worked case of the steady-state ratio, and the year window read from the settings); both errors are now caught. The main number did not move.
- Diagnostic only, not a setting: a decline of 5.5 points needs K / (L + P) of about 3.4; the main route gives 8.2. The routes were chosen before any result, and no value was tuned.

## 5. What it does not do
It does not reproduce the 5.5 points, and does not show how the author got it. The miss says nothing about an error of the author: the step that matters is not printed. It does not reach the journal note's figure of around 14 percent of the US decline, whose text could not be opened. It does not compute the robot share of capital again; 2.25 percent is taken as printed from the cited study (Graetz and Michaels, 2015). The simulations of Figure 1 are not rebuilt.

## 6. Choices the paper does not state
The ratio of traditional capital to labor (switch `kappa_route`, main option `solow_pre`). The main number depends on this choice entirely: the run prints the decline for other values of the ratio. The reading of the printed 2.25 percent as robots over all capital, robots included. The ratio taken as traditional capital over labor plus automation capital, as in equation (4), rather than over labor alone (that reading gives about 11.1 points). The release of the World Development Indicators (the current one; the paper used the 2015 release). The averaging of the investment rate (arithmetic mean of 14 annual rates). All are listed in `out/choices.tsv` with their place in the paper.

## 7. How to get the data
Two public series of the World Bank's World Development Indicators for the United States, through the open API, no sign-in: NE.GDI.TOTL.ZS (gross capital formation, percent of GDP) and SP.POP.GROW (population growth, annual percent). The addresses and file hashes are in `inputs/SOURCES.tsv`. Save each JSON answer under the name given there.

## 8. How to run it
Python 3 (tested with 3.11), standard library only. From the folder `improved/`, with the two series saved in `inputs/`:
`python3 code/run_all.py inputs` writes `out/results.txt`, `out/results.json` and `out/checks.txt`.
`python3 test/test_chain.py inputs` runs the formula tests and the planted errors.

## 9. Files
All in `improved/`: `code/` (the step and its settings), `test/` (printed targets, checks, tests), `inputs/SOURCES.tsv` (where to get the two series), `out/` (results, checks, choices), `log/frozen.txt` (the note written before any result: main number, match rule, inputs, choices and tests).
