# Frost, Heat and Drought Risk for Winter Wheat in Freising (1990 to 2025)

**Author:** Fabian  
**Version:** 1.0 (29 December 2026). Adds the Bavaria-wide results, the QGIS map and a command-line tool for any station  
**Code and Data:** [github.com/agtechfabian/freising-crop-weather](https://github.com/agtechfabian/freising-crop-weather)

---

## Summary

Between 1991–2000 and 2016–2025, the growing season for winter wheat at Weihenstephan accumulated about **16% more warmth** (growing degree days), and heat and drought stress rose clearly.

- **Heat:** June days above 25 °C went from 7.1 to 12.5 per season (+76%), about five more stressful days around flowering.
- **Drought:** The longest dry spell between April and June grew by about four days, moving from 11.7 to 15.9 days.
- **Frost:** Late frost days did not fall (2.3 vs 2.9, a change driven mostly by the cold April of 2021). Because warmer winters push the crop to its frost-sensitive stages earlier, each spring frost may now do more harm.

- **Bavaria:** The same pattern holds across 54 to 57 long-record DWD stations. June heat days rose at 56 of 57 stations (median +6.6 days), most in the low valleys of Franconia, the Upper Palatinate and the Danube. Five stations are in the top third for both heat and drought, led by Kitzingen.

_Key Limitation:_ The indicators use fixed calendar windows rather than the crop's actual growth stages, and the station lacks records from 2005 to 2008.

---

## 1. Question

Three kinds of weather hurt winter wheat most: **frost after stem elongation**, **heat at flowering**, and **spring dry spells**. This report addresses the question: _How have frost, heat and drought risk for winter wheat in Freising changed since 1990?_ The answers are vital for farmers making decisions on sowing dates, variety selection, and irrigation management.

---

## 2. Data

Daily climate observations were sourced from the German Weather Service (DWD), station **05404 Weihenstephan-Dürnast**. The data is open under the CC BY 4.0 licence (source: Deutscher Wetterdienst) and was downloaded on 12 November 2026 (Freising) and 14 November 2026 (the Bavarian stations).

> **Note on Data Gap:** The station has no records from 1 January 2005 to 7 November 2008, meaning seasons 2005 through 2008 are omitted from the analysis.

---

## 3. Method

An agricultural season is named by its harvest year and runs from **1 October to 31 July**. For each season from 1990 to 2025, four key indicators were calculated:

| Indicator               | Window          | Rule                            | Why                      |
| :---------------------- | :-------------- | :------------------------------ | :----------------------- |
| **Growing degree days** | 1 Oct to 31 Jul | Sum of daily mean above 0 °C    | Overall warmth           |
| **Late frost days**     | 1 Apr to 31 May | Daily minimum ≤ −2 °C           | Damages the exposed ear  |
| **Heat days**           | 1 to 30 Jun     | Daily maximum > 25 °C           | Heat stress at flowering |
| **Longest dry spell**   | 1 Apr to 30 Jun | Longest run of days < 1 mm rain | Peak water use           |

- **Data Integrity:** A season was left out of an indicator if any day in its window was missing, ensuring a data gap never looks like "no frost" or "no rain".
- **Expert review:** The thresholds were reviewed by Prof. Dr. Thorsten Haase (HSWT, Plant production) in November 2026. He confirmed the season, growing degree day, frost and drought rules, including −2 °C air minimum at 2 m for frost (ground temperature data are hard to obtain). On his advice the heat threshold was lowered from 30 °C (used in v0.1) to 25 °C.
- **Analysis:** Each indicator was plotted alongside a 10-season rolling mean, comparing the decade averages of 1991–2000 and 2016–2025. The underlying logic is checked by 14 automated `pytest` tests.

---

## 4. Results

<img src="../results/indicators_over_time.png" width="90%" alt="Four indicators per season with a 10-season rolling mean">

| Season average                      | 1991–2000 | 2016–2025 | Change                    |
| :---------------------------------- | :-------: | :-------: | :------------------------ |
| **Growing degree days** (°C days)   |   2287    |   2649    | +362 (+16%)               |
| **Late frost days**                 |    2.3    |    2.9    | +0.6 (≈ 2.1 without 2021) |
| **June heat days** (max > 25 °C)    |    7.1    |   12.5    | +5.4 days (+76%)          |
| **Longest spring dry spell** (days) |   11.7    |   15.9    | +4.2 days (9 seasons)     |

- **Warmth:** Nine of the last ten seasons recorded more than 2,500 °C days—a threshold reached only once during the 1990s (in 1994). Season 2024 was the warmest on record at 3,011 °C days.
- **Heat:** In the 1990s, no June had more than 13 days above 25 °C. In 2016–2025, half of the Junes had 14 or more (2017, 2019, 2021, 2022 and 2025), with 18 in 2019. The hottest June in the record remains 2003, with 21 heat days.
- **Drought:** Spring dry spells lasting three weeks or more occurred only once in the 1990s (1992). In the past decade, they happened three times (2019, 2023, and 2025), with 2019 holding the record at 25 consecutive dry days.

## 5. Bavaria-wide

The same pipeline was run on every DWD daily station in Bavaria with a record covering 1990 to 2025 (68 stations). A station got a change value for an indicator only if it had at least 7 seasons with a value in each decade, which left 54 to 57 stations per indicator.

<img src="../results/bavaria_wheat_risk_map.png" width="85%" alt="Map of Bavarian stations by strong rise in June heat, spring drought, both or neither">

- **Warmth** rose at all 56 stations with data (median +308 °C days).
- **June heat days** rose at 56 of 57 stations (median +6.6). The biggest rises were Möhrendorf-Kleinseebach (+10.4), Regensburg (+10.0) and Kitzingen (+9.8). The lower the station, the bigger the rise (correlation with elevation −0.7).
- **Spring dry spells** grew at 49 of 54 stations (median +2.4 days), most from Lower Franconia through the Altmühl valley.
- **Both together:** Kitzingen, Möhrendorf-Kleinseebach, Nürnberg-Netzstall, Tirschenreuth-Lodermühl and Eichstätt-Landershofen are in the top third for both. "Strong" is a ranking inside Bavaria, not a damage threshold.
- **Freising** ranks 37 of 57 for the heat rise and 14 of 54 for the drought rise.

---

## 6. A Tool for Any Station

The whole analysis now runs for any DWD station with one command, for example `python src/toolkit.py --station 3668` for Nürnberg. It downloads the record, calculates the four indicators for every season and saves the decade comparison. For Nürnberg, June heat days rose from 8.8 to 16.1 per season.

---

## 7. What It Means for a Farmer

Heat and drought around flowering are no longer rare occurrences in Freising. Consequently, **heat-tolerant, earlier-flowering crop varieties** and **water-saving soil management practices** warrant serious attention. Furthermore, late frost risk has not disappeared; because warmer winters cause crops to develop earlier, identical spring frost events now encounter plants at more vulnerable growth stages.

---

## 8. Limitations and Next Steps

- **Fixed Calendar Windows:** The model ignores actual crop growth stages.
- **Station Limits:** Freising relies on one station with a data gap from 2005 to 2008. In Bavaria, whole regions rest on one or two stations, so the map shows points, not a surface.
- **Statistical Scope:** Ten-season averages fluctuate significantly with a single extreme year, and no formal significance testing was performed.
- **Weather vs. Yield:** Indicators measure stressful weather events rather than direct crop yield losses.

**Next steps:** Replace the fixed dates with modelled growth stages, and link the weather indicators to yield data so the risk can be expressed in tonnes per hectare.
