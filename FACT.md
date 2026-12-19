# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r={(x['area_code'],x['scenario'],int(x['year'])):x for x in csv.DictReader(open('data/population-projections.csv'))}
p=lambda a,s,y,c='population': int(r[(a,s,y)][c])
b={y:p('EU27_2020','Baseline',y) for y in range(2022,2101)}
print(max(b,key=b.get), max(b.values()), b[2022], b[2100], p('EU27_2020','No migration',2100))
for a in ['IT','ES','LV','LT','EL','HR','BG','LU','MT','SE','IE']: print(a, p(a,'Baseline',2022), p(a,'Baseline',2100), p(a,'No migration',2100))
print(r[('EU27_2020','Baseline',2022)]['share_65_plus'], r[('EU27_2020','Baseline',2100)]['share_65_plus'])
for y in (2022,2050): print(y, p('EU27_2020','Baseline',y,'age_15_64')/p('EU27_2020','Baseline',y,'age_65_plus'))
print(len(r))
PY
```

Expected: EU peak 2026 at 453,303,452; 2022 446,735,291; 2100 baseline 419,461,737 (-6%), no migration 294,909,040 (-34%). Italy 59.0m to 50.2m baseline, 28.2m no migration; Spain 47.4m to 45.1m, 24.3m. Latvia -38%, Lithuania -37% baseline (no migration -34%, -37%); Greece -30%; Croatia -27%; Bulgaria -26%; Luxembourg +55%, Malta +46%, Sweden +27%, Ireland +16%. 15 of 27 EU countries shrink by 2100 in the baseline. 65+ share 21.1% (2022), 32.5% (2100). Working-age per 65+: 3.03 (2022), 1.98 (2050). 15,642 rows.
