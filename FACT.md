# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r={(x['area_code'],x['scenario'],int(x['year'])):x for x in csv.DictReader(open('data/population-projections.csv'))}
p=lambda a,s,y,c='population': int(r[(a,s,y)][c])
b={y:p('EU27_2020','Baseline',y) for y in range(2025,2101)}
print(max(b,key=b.get), max(b.values()), b[2025], b[2100], p('EU27_2020','No migration',2100))
for a in ['IT','ES','LV','LT','PL','EL','HR','BG','SK','LU','MT','SE','IE']: print(a, p(a,'Baseline',2025), p(a,'Baseline',2100), p(a,'No migration',2100))
print(r[('EU27_2020','Baseline',2025)]['share_65_plus'], r[('EU27_2020','Baseline',2100)]['share_65_plus'])
for y in (2025,2050): print(y, p('EU27_2020','Baseline',y,'age_15_64')/p('EU27_2020','Baseline',y,'age_65_plus'))
print(len(r))
PY
```

Expected: EU peak 2029 at 453,339,288; 2025 451,770,124; 2100 baseline 398,788,810 (-12%), no migration 268,929,829 (-40%). Italy 58.9m to 44.8m baseline (-24%), 26.8m no migration; Spain 49.1m to 49.8m, 23.8m. Latvia -34%, Lithuania -33%, Poland -32%, Greece -30%, Bulgaria -28%, Croatia -27%, Slovakia -27%; Luxembourg +36%, Malta +26%, Ireland +15%, Sweden +10%. 18 of 27 EU countries shrink by 2100 in the baseline. 65+ share 21.9% (2025), 33.6% (2100). Working-age per 65+: 2.90 (2025), 1.99 (2050). 17,024 rows. Previous round (EUROPOP2023, archive/2023-round/proj_23np.csv): 419,461,737 in 2100.
