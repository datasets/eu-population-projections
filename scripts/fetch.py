"""Download Eurostat's EUROPOP2025 population projections (proj_25np) into archive/.
    python3 scripts/fetch.py        (standard library only)

One filtered SDMX-CSV query: the baseline and the six sensitivity tests, both sexes, total
population and three broad age groups (under 15, 15-64, 65 and over), every country and aggregate,
2025-2100. Writes archive/proj_25np.csv (as downloaded) and archive/sources.json (URL, bytes,
sha256, date). Requests carry an identified User-Agent with a project contact; no personal details.
"""
import datetime, hashlib, json, pathlib, time, urllib.request

ARCHIVE = pathlib.Path(__file__).resolve().parent.parent / "archive"
UA = "datahub-commons-refresh/1.0 (+https://github.com/datasets; hello@datahub.io)"
URL = ("https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/proj_25np/"
       "A.T.TOTAL+Y_LT15+Y15-64+Y_GE65.BSL+NMIGR+LMIGR+HMIGR+LFRT+LMRT+DCONV.PER./"
       "?format=SDMX-CSV&compressed=false")

for attempt in range(1, 6):
    try:
        with urllib.request.urlopen(urllib.request.Request(URL, headers={"User-Agent": UA}), timeout=300) as r:
            body = r.read()
        break
    except Exception as e:  # noqa: BLE001 - retry network errors, then fail loudly
        if attempt == 5:
            raise SystemExit(f"fetch: {URL}: {e}")
        time.sleep(10 * attempt)
(ARCHIVE / "proj_25np.csv").write_bytes(body)
print(f"{URL}: {len(body)} bytes")
meta = {"retrieved": datetime.date.today().isoformat(), "userAgent": UA, "dataset": "proj_25np (EUROPOP2025)",
        "files": [{"name": "proj_25np.csv", "url": URL, "bytes": len(body), "sha256": hashlib.sha256(body).hexdigest()}]}
(ARCHIVE / "sources.json").write_text(json.dumps(meta, indent=2) + "\n")
