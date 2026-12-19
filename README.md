The EU's population peaks at about 453 million in 2026 and falls to about 420 million by 2100 in Eurostat's baseline projection. With zero net migration it would fall by a third, to under 300 million, and Italy and Spain would lose about half their people. This dataset gives Eurostat's EUROPOP2023 projections of the population on 1 January, every year from 2022 to 2100, for the 27 EU countries, Iceland, Norway, Switzerland and the EU and euro area totals, in the baseline and five what-if scenarios, with people under 15, 15-64 and 65 and over.

This is a frozen snapshot of EUROPOP2023, retrieved 19 December 2026 (see Upkeep).

## What stands out

- **Migration decides the size.** In the baseline the EU has 420 million people in 2100, 6% fewer than in 2022. With net migration set to zero from 2023 it has 295 million, 34% fewer. Italy falls from 59 million to 28 million and Spain from 47 million to 24 million.
- **The Baltics shrink either way.** Latvia and Lithuania lose more than a third of their people by 2100 in the baseline, about as much as with zero net migration. Greece loses 30%, Croatia and Bulgaria about a quarter.
- **Some countries keep growing.** Luxembourg (+55%), Malta (+46%), Sweden (+27%) and Ireland (+16%) grow by 2100 in the baseline; 15 of the 27 EU countries shrink.
- **One in three over 65.** People aged 65 and over make up 21% of the EU in 2022 and 32% in 2100. There are three people of working age (15-64) for each person aged 65 or over in 2022, and fewer than two by 2050.

## Data

### data/eu27.csv

The EU-27 only, one row per scenario and year (474 rows). Same columns as below.

### data/population-projections.csv

One row per area, scenario and year, 2022-2100 (15,642 rows: 33 areas, 6 scenarios, 79 years):

- `area_code`, `area`: the 27 EU countries, Iceland, Norway, Switzerland, the EU-27 and the euro area, both as 20 countries (without Bulgaria) and as 21 (with Bulgaria, which joined in 2026); each aggregate has the same members in every year. Codes are Eurostat's: two-letter ISO codes except EL for Greece.
- `scenario`: Baseline, or one of five variants that change a single assumption from 2023 onwards: No migration (net migration zero every year), Lower migration and Higher migration (non-EU immigration a third lower or higher), Lower fertility (fertility rates 20% lower) and Lower mortality (about two more years of life expectancy at birth by 2070).
- `year`: population on 1 January. 2022 is the observed starting population and is the same in every scenario.
- `population`, `age_0_14`, `age_15_64`, `age_65_plus`: people, total and by age group.
- `share_65_plus`: people aged 65 and over as a percentage of the total.

## Caveats

- **Projections, not forecasts.** Each scenario shows what follows from its assumptions about fertility, life expectancy and migration. The no-migration scenario is a thought experiment, not a policy option Eurostat thinks likely.
- **Starts from 2022.** EUROPOP2023 was made from the population on 1 January 2022 and data available in early 2023, so its figures for 2023-2026 can differ from the populations since measured.

## Source and licence

Source: Eurostat, "Population on 1st January by age, sex and type of projection" (proj_23np), EUROPOP2023; baseline released March 2023, sensitivity tests May 2023 (https://ec.europa.eu/eurostat/databrowser/view/proj_23np/default/table). Methodology: https://ec.europa.eu/eurostat/cache/metadata/en/proj_23n_esms.htm. [`archive/`](https://github.com/datasets/eu-population-projections/tree/main/archive) holds the SDMX-CSV as downloaded and `sources.json` (URL, size, sha256, retrieval date).

Licence: Creative Commons Attribution 4.0 under Eurostat's reuse policy (Commission Decision 2011/833/EU; https://ec.europa.eu/eurostat/web/main/help/copyright-notice). Credit: Eurostat, EUROPOP2023. The data were selected and reshaped, the scenarios given English labels and the share aged 65 and over calculated by DataHub; Eurostat is not responsible for these changes or for interpretations of the data.

## Upkeep

Frozen snapshot of EUROPOP2023, retrieved 19 December 2026. Eurostat publishes a new round of projections every three years or so; that will be a new dataset or a new version of this one. To rebuild, run [`scripts/fetch.py`](https://github.com/datasets/eu-population-projections/tree/main/scripts) and then `scripts/build.py` with Python 3 (standard library only).
