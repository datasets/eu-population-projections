The EU's population peaks at about 453 million in 2029 and falls to about 400 million by 2100 in Eurostat's latest baseline projection. With no net migration it would fall to about 270 million, two-fifths fewer than today, and Italy and Spain would lose about half their people. This dataset gives Eurostat's 2025 round of projections (EUROPOP2025, published in 2026): the population on 1 January every year from 2025 to 2100 for the 27 EU countries, Iceland, Norway, Switzerland, the EU and the euro area, in the baseline and six what-if scenarios, with people under 15, 15-64 and 65 and over.

## What stands out

- **Eurostat now projects a smaller EU.** The baseline has 399 million people in 2100, 12% fewer than in 2025. The previous round, published in 2023, had 419 million.
- **Migration decides the size.** With net migration set to zero from 2026, the EU has 269 million people in 2100, 40% fewer than in 2025. Italy falls from 59 million to 27 million and Spain from 49 million to 24 million.
- **The biggest falls are in the east and south.** Latvia, Lithuania, Poland and Greece lose about a third of their people by 2100 in the baseline, Bulgaria, Croatia and Slovakia more than a quarter, and Romania and Italy almost a quarter.
- **Some countries end up bigger.** Within the EU, Luxembourg (+36%), Malta (+26%), Ireland (+15%) and Sweden (+10%) gain most between 2025 and 2100 in the baseline, though all four peak before 2100 and then decline. 18 of the 27 EU countries end up smaller.
- **One in three over 65.** People aged 65 and over make up 22% of the EU in 2025 and 34% in 2100. There are about three people of working age (15-64) for each person aged 65 or over now, and two by 2050.

## Data

### data/eu27.csv

The EU-27 only, one row per scenario and year (532 rows). Same columns as below.

### data/population-projections.csv

One row per area, scenario and year, 2025-2100 (17,024 rows: 32 areas, 7 scenarios, 76 years):

- `area_code`, `area`: the 27 EU countries, Iceland, Norway, Switzerland, the EU-27 and the euro area (21 countries, including Bulgaria, which joined in 2026); each aggregate has the same members in every year. Codes are Eurostat's: two-letter ISO codes except EL for Greece.
- `scenario`: Baseline, or one of six variants that each change one set of the baseline's assumptions: No migration (net migration zero every year from 2026), Lower migration and Higher migration (non-EU immigration a third lower or higher from 2026), Lower fertility (fertility rates 20% lower from 2034, moving there gradually from 2027), Lower mortality (life expectancy at birth two years higher than in the baseline by 2080) and Delayed convergence (countries keep their own migration trends for longer, to 2040, and draw in more migrants as their working-age population shrinks).
- `year`: population on 1 January. 2025 is the observed starting population; 2025 and 2026 are the same in every scenario.
- `population`, `age_0_14`, `age_15_64`, `age_65_plus`: people, total and by age group.
- `share_65_plus`: people aged 65 and over as a percentage of the total.

## Caveats

- **Projections, not forecasts.** Each scenario shows what follows from its assumptions about fertility, life expectancy and migration. The no-migration scenario is a thought experiment, not a policy option Eurostat thinks likely.
- **Starts from 2025.** The projections start from the population on 1 January 2025, so the figures for 2026 can differ from the populations since measured.

## Source and licence

Source: Eurostat, "Population on 1st January by age, sex and type of projection" (proj_25np), EUROPOP2025; baseline and no-migration scenario released April 2026, the other scenarios May-June 2026 (https://ec.europa.eu/eurostat/databrowser/view/proj_25np/default/table). Methodology: https://ec.europa.eu/eurostat/cache/metadata/en/proj_25n_esms.htm. [`archive/`](https://github.com/datasets/eu-population-projections/tree/main/archive) holds the SDMX-CSV as downloaded and `sources.json` (URL, size, sha256, retrieval date).

Licence: Creative Commons Attribution 4.0 under Eurostat's reuse policy (Commission Decision 2011/833/EU; https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Credit: Eurostat, EUROPOP2025. The data were selected and reshaped, the scenarios given English labels and the share aged 65 and over calculated by DataHub; Eurostat is not responsible for these changes or for interpretations of the data.

## Upkeep

Frozen snapshot of EUROPOP2025, retrieved 23 December 2026. It replaced the 2023 round (EUROPOP2023), which is in this repository's history and in `archive/2023-round/`. Eurostat publishes a new round every three years or so. To rebuild, run [`scripts/fetch.py`](https://github.com/datasets/eu-population-projections/tree/main/scripts) and then `scripts/build.py` with Python 3 (standard library only).
