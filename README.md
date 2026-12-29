# `A-05` — Techno-Economic & Exergy Optimization of Solar-Assisted Biogas Upgrading Plant

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Process Design & Optimization | **Tier:** Advanced | **Priority Score:** 8.22/10 (Rank #29)  
> **Contribution Class:** `Integration + Exergy-TEA` | **Data Provenance:** `literature_parameterized_tea`

## Engineering Problem
India's SATAT / CBG plants face high parasitic electricity/heat loads when upgrading raw biogas (55–65% CH₄, 35–45% CO₂, H₂S trace) to >95% biomethane via amine scrubbing or water/PSA scrubbing.

## Scope & Implementation Summary
Exergy and Levelized Cost of Biomethane (LCOB) techno-economic optimizer coupling solar PV/thermal utilities with CO2/CH4 biogas upgrading.

## Mathematical Model & Governing Equations
- Exergy efficiency: $\eta_{ex} = \frac{\dot{m}_{CBG} e_{CBG}}{\dot{m}_{biogas} e_{biogas} + \dot{W}_{elec} + \dot{E}_{solar}}$
- LCOB: $\mathrm{LCOB} = \frac{\mathrm{CRF}\cdot CAPEX + OPEX}{E_{CBG,yr}}$ ($/MMBtu or INR/kg)

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/solar-biogas-upgrading-tea.git
cd solar-biogas-upgrading-tea
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m solar_biogas.cli --out-dir results
```

## Repository Layout
```text
solar-biogas-upgrading-tea/
├── src/solar_biogas/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- Szlęk, A., et al. (2018). *Energy Convers. Manag.* — biogas upgrading exergy efficiency.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/solar-biogas-upgrading-tea`.
