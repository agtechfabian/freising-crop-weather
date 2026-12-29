# Project 1 retrospective: Freising Crop-Season Weather Toolkit

**Dates:** 9 Nov to 29 Dec 2026 · **Result:** release v1.0, a command-line tool for any DWD station, 14 tests, report v1.0, 50 commits

| Version | Date | What it added |
| :------ | :--- | :------------ |
| v0.1 | 12 Nov | Freising answer: four wheat indicators, 1990 to 2025 |
| v0.2 | 14 Nov | Same analysis for 68 Bavarian stations |
| v0.3 | 17 Nov | Heat threshold lowered to 25 °C after expert review |
| v0.4 | 27 Dec | QGIS map of where heat and drought rose together |
| v1.0 | 29 Dec | Command-line tool for any station, report v1.0 |

## What worked
- **Small steps with proof.** Each step was 20 to 90 minutes and ended with something I could show: a chart, a test passing, a commit. That kept the project moving through lectures and a scholarship deadline.
- **Releasing early.** v0.1 was public after four days. Every later version improved something real instead of waiting for a perfect finish.
- **Expert review.** Prof. Dr. Thorsten Haase (HSWT, Plant production) checked my thresholds. On his advice I lowered the June heat threshold from 30 °C to 25 °C, which changed the Freising result from 0.6 to 2.1 heat days to 7.1 to 12.5.
- **Agronomy first, code second.** Every number in `config.py` has a one-line reason from wheat physiology, so the results can be defended to a farmer, not only to a programmer.

## What was hard
- **Git at the start.** I had never used it. Choosing which files to commit, instead of saving everything at once, only made sense after a few weeks.
- **Messy real data.** DWD has no Freising data from 2005 to 2008. I made the code skip any season with a missing day, so a gap never looks like "no frost" or "no rain".
- **My own setup.** My Python 3.15 environment broke numpy, so I rebuilt it with Python 3.13 and fixed an SSL certificate error with `pip-system-certs`.

## What I would change next time
- **Write more of the code myself.** Much of the code was drafted with an AI assistant. Next time I will write the core functions and their tests first, and use AI to review them.
- **Commit smaller and more often**, as soon as one piece works.
- **Check claims against what I measured.** "16% warmer" was wrong: growing degree days rose 16%, which is not the same as temperature.

## What I can do now that I couldn't in November
- Download, clean and analyse 35 years of daily DWD station data with pandas, and plot trends with matplotlib.
- Turn agronomic knowledge into tested Python functions, with 14 pytest tests.
- Run one pipeline on 68 stations, map the results in QGIS, and package it as a command-line tool.
- Use Git and GitHub: commits, `.gitignore`, versioned releases.

## What I take into Project 2
- The core of Project 2, Freising fields from space (Sentinel-2 NDVI for 36 wheat, maize and hop fields in 2025), already exists. Next I will finish it properly, with a short report and a release, and write more of the code myself.