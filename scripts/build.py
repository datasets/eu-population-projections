"""Build data/*.csv from archive/proj_23np.csv (Eurostat EUROPOP2023).
    python3 scripts/build.py        (standard library only)

population-projections.csv: one row per area, scenario and year, with the total population on
1 January, the three broad age groups and the share aged 65 and over. eu27.csv: the same for the
EU-27 only (the chart's input). 2022 is the observed starting population, the same in every
scenario. Stops if the header changes, a value is missing or flagged, a combination is missing, or
the age groups do not add up to the total.
"""
import csv, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SCENARIOS = {"BSL": "Baseline", "NMIGR": "No migration", "LMIGR": "Lower migration",
             "HMIGR": "Higher migration", "LFRT": "Lower fertility", "LMRT": "Lower mortality"}
AGES = {"TOTAL": "population", "Y_LT15": "age_0_14", "Y15-64": "age_15_64", "Y_GE65": "age_65_plus"}
AREAS = {
    "EU27_2020": "European Union (27)", "EA21": "Euro area (21 countries, with Bulgaria)", "EA20": "Euro area (20 countries, without Bulgaria)",
    "AT": "Austria", "BE": "Belgium", "BG": "Bulgaria", "CY": "Cyprus", "CZ": "Czechia", "DE": "Germany",
    "DK": "Denmark", "EE": "Estonia", "EL": "Greece", "ES": "Spain", "FI": "Finland", "FR": "France",
    "HR": "Croatia", "HU": "Hungary", "IE": "Ireland", "IT": "Italy", "LT": "Lithuania", "LU": "Luxembourg",
    "LV": "Latvia", "MT": "Malta", "NL": "Netherlands", "PL": "Poland", "PT": "Portugal", "RO": "Romania",
    "SE": "Sweden", "SI": "Slovenia", "SK": "Slovakia", "CH": "Switzerland", "IS": "Iceland", "NO": "Norway",
}
HEADER = ["DATAFLOW", "LAST UPDATE", "freq", "projection", "sex", "age", "unit", "geo", "TIME_PERIOD",
          "OBS_VALUE", "OBS_FLAG", "CONF_STATUS"]

with open(ROOT / "archive" / "proj_23np.csv", newline="", encoding="utf-8") as f:
    r = csv.DictReader(f)
    if r.fieldnames != HEADER:
        raise SystemExit(f"build: header changed: {r.fieldnames}")
    v = {}
    for x in r:
        if x["OBS_VALUE"] == "" or x["OBS_FLAG"] or x["CONF_STATUS"]:
            raise SystemExit(f"build: missing or flagged value: {x}")
        if x["geo"] not in AREAS:
            raise SystemExit(f"build: unknown area {x['geo']}")
        v[(x["geo"], x["projection"], int(x["TIME_PERIOD"]), x["age"])] = int(x["OBS_VALUE"])

years = range(2022, 2101)
rows = []
for geo, name in AREAS.items():
    for code, scen in SCENARIOS.items():
        for y in years:
            try:
                n = {col: v[(geo, code, y, age)] for age, col in AGES.items()}
            except KeyError as e:
                raise SystemExit(f"build: missing {e}")
            parts = n["age_0_14"] + n["age_15_64"] + n["age_65_plus"]
            if abs(parts - n["population"]) > 5:
                raise SystemExit(f"build: {geo} {code} {y}: age groups {parts} != total {n['population']}")
            share = round(100 * n["age_65_plus"] / n["population"], 1)
            rows.append([geo, name, scen, y, n["population"], n["age_0_14"], n["age_15_64"], n["age_65_plus"], share])
for scen in SCENARIOS.values():  # 2022 is observed: identical across scenarios
    if [x[4] for x in rows if x[3] == 2022 and x[2] == scen] != [x[4] for x in rows if x[3] == 2022 and x[2] == "Baseline"]:
        raise SystemExit(f"build: 2022 differs in {scen}")

header = ["area_code", "area", "scenario", "year", "population", "age_0_14", "age_15_64", "age_65_plus", "share_65_plus"]


def write(path, out):
    with open(ROOT / "data" / path, "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows(out)
    print(f"data/{path}: {len(out)} rows")


write("population-projections.csv", rows)
write("eu27.csv", [x for x in rows if x[0] == "EU27_2020"])
