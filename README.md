# Improvement of "A Note on the Implications of Automation for Economic Growth and the Labor Share" (Prettner)

Macroeconomic Dynamics, 2019; read in its discussion paper version, "The implications of automation for economic growth and the labor share", Hohenheim Discussion Papers in Business, Economics and Social Sciences 18-2016.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy: Python code, written from the paper by the census project, for the step from the printed robot share of the capital stock to the fall of the labor share in equation (9). The ratio of traditional capital to labor that this step needs is not printed in the paper; it is a named switch, filled in the main run from the paper's own Solow model and public World Bank data. Everything is in `improved/`. It holds none of the author's materials and no input data.

## Where to get the original materials

- **The paper** (discussion paper, 2016): https://hdl.handle.net/10419/147306. The journal note (2019): https://doi.org/10.1017/S1365100517000098. The author published no code and no data. Section 2 of the report lists the places searched.
- **Robot share of the capital stock, 2.25 percent in 2007**: printed in the paper, cited to Graetz and Michaels (2015), "Robots at Work", CEPR Discussion Paper 10477. Used as printed.
- **World Bank, World Development Indicators** (public, no sign-in), United States, 2000 to 2013:
  gross capital formation in percent of GDP, https://api.worldbank.org/v2/country/USA/indicator/NE.GDI.TOTL.ZS?format=json&date=1960:2013&per_page=100,
  and population growth in annual percent, https://api.worldbank.org/v2/country/USA/indicator/SP.POP.GROW?format=json&date=1960:2013&per_page=100.
  Save each answer in `improved/inputs/` under the name given in `improved/inputs/SOURCES.tsv`, which also holds the hashes of the copies used.

## Running

Python 3, standard library only. From `improved/`, with the two files in `inputs/`:

    python3 code/run_all.py inputs        # the chain, out/results.txt and out/checks.txt
    python3 test/test_chain.py inputs     # formula tests and planted errors
