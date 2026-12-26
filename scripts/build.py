#!/usr/bin/env python3
"""Yields on German government bonds by years to maturity: daily since August 1997, monthly since September 1972, from the
Bundesbank's term structure of interest rates on listed Federal securities. Standard library only.

python3 scripts/build.py            fetch, save in archive/, build data/
python3 scripts/build.py --offline  rebuild from archive/
Then python3 scripts/guard.py ... (see .github/workflows/update.yml) compares with the published version.
"""
import csv, datetime, gzip, io, re, sys, time, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
URL = 'https://api.statistiken.bundesbank.de/rest/data/BBSIS/{}.I.ZST.ZI.EUR.S1311.B.A604..R.A.A._Z._Z.A?format=csv&lang=en'
YEARS = (1, 2, 3, 5, 7, 10, 15, 20, 30)
# file: (letter in the series key, how the title ends, date pattern, first date, fewest rows, most days since the newest)
FILES = {'daily': ('D', 'daily data', r'\d{4}-\d\d-\d\d', '1997-08-07', 7459, 14), 'monthly': ('M', 'monthly data', r'\d{4}-\d\d', '1972-09', 651, 75)}
def fetch(url):
    for i in range(5):
        try: return urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'DataHub (+https://datahub.io)'}), timeout=180).read()
        except OSError:
            if i == 4: raise
            time.sleep(15 * (i + 1))
live = '--offline' not in sys.argv
for name, (letter, ending, pattern, first, fewest, stale) in FILES.items():
    raw = ROOT / 'archive' / f'{name}.csv.gz'; cols = [f'yield_{y}_year' for y in YEARS]
    if live:
        rows = list(csv.reader(io.StringIO(fetch(URL.format(letter)).decode('utf-8-sig')))); time.sleep(1); at = {}
        for y in YEARS:
            key = f'BBSIS.{letter}.I.ZST.ZI.EUR.S1311.B.A604.R{y:02d}XX.R.A.A._Z._Z.A'; hit = [i for i, c in enumerate(rows[0]) if c == key]; assert len(hit) == 1, ('series gone', key)
            title = rows[1][hit[0]]; assert title.replace('1.0 year /', '1.0 years /') == f'Term structure of interest rates on listed Federal securities (method by Svensson) / residual maturity of {y}.0 years / {ending}', ('series now says something else', title)
            at[y] = hit[0]
        unit = [r for r in rows[1:12] if r[0] == 'BBK_UNIT_ENG' or r[0] == 'unit']; assert unit and all(r[i].lower() in ('percent', 'prozent', '') for r in unit for i in at.values()), ('unit changed', unit)
        t = io.StringIO(); w = csv.writer(t, lineterminator='\n'); w.writerow(['date'] + cols)
        for r in rows[1:]:
            v = [r[i] if r[i] != '.' else '' for i in at.values()] if re.fullmatch(pattern, r[0]) else []
            if any(v): w.writerow([r[0]] + v)   # weekends and holidays have no value
        raw.parent.mkdir(exist_ok=True); raw.write_bytes(gzip.compress(t.getvalue().encode(), 9, mtime=0))
    R = list(csv.DictReader(io.StringIO(gzip.decompress(raw.read_bytes()).decode()))); dates = [r['date'] for r in R]
    assert dates == sorted(set(dates)) and dates[0] == first and len(R) >= fewest, ('rows missing', name, dates[0], len(R))
    if live: assert (datetime.date.today() - datetime.date.fromisoformat((dates[-1] + '-28')[:10])).days <= stale, ('source has stopped', name, dates[-1])
    start = {'yield_30_year': {'daily': '2000-08-01', 'monthly': '2000-01'}[name], 'yield_20_year': {'daily': first, 'monthly': '1986-06'}[name], 'yield_15_year': {'daily': first, 'monthly': '1986-06'}[name]}
    for r in R:
        for c in cols:
            if r['date'] >= start.get(c, first): assert r[c] != '' and -2 < float(r[c]) < 15, ('blank or implausible', name, r['date'], c, r[c])
        v = [float(r[c]) for c in cols if r[c]]; assert max(abs(a - b) for a, b in zip(v, v[1:])) < 2, ('neighbouring maturities far apart', name, r)
    for a, b in zip(dates, dates[1:]):
        if name == 'daily': assert (datetime.date.fromisoformat(b) - datetime.date.fromisoformat(a)).days <= 6, ('days missing', a, b)
        else: assert int(b[:4]) * 12 + int(b[5:]) - int(a[:4]) * 12 - int(a[5:]) == 1, ('month missing', a, b)
    key = 'date' if name == 'daily' else 'month'
    with open(ROOT / 'data' / f'{name}.csv', 'w', newline='') as h:
        w = csv.writer(h, lineterminator='\n'); w.writerow([key] + cols)
        for r in R: w.writerow([(r['date'] + '-01')[:10]] + [f'{float(r[c]):.2f}'.replace('-0.00', '0.00') if r[c] else '' for c in cols])
    print(name, len(R), dates[0], R[-1])
# the monthly figure must sit within the range of that month's days
D = {}; M = {}
for r in csv.DictReader(open(ROOT / 'data' / 'daily.csv')): D.setdefault(r['date'][:7], []).append(float(r['yield_10_year']))
for r in csv.DictReader(open(ROOT / 'data' / 'monthly.csv')):
    d = D.get(r['month'][:7])
    if d and len(d) > 15: M[r['month']] = min(d) - .01 <= float(r['yield_10_year']) <= max(d) + .01
bad = [m for m, ok in M.items() if not ok]; print(len(bad), 'months outside their days', bad[:5]); assert len(bad) <= 3, ('monthly and daily files disagree', bad[-3:])
