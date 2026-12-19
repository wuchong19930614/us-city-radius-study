"""Summarize QuickWhere's city radius observations using the standard library."""
import argparse
import csv
from pathlib import Path
from statistics import median

radii = [5, 10, 15, 20, 25, 30, 50]
parser = argparse.ArgumentParser()
parser.add_argument('miles', nargs='?', type=int, choices=radii, default=25)
miles = parser.parse_args().miles
base = Path(__file__).parent
with (base / 'sample.csv').open(encoding='utf-8') as f:
    ids = {row['geoid'] for row in csv.DictReader(f)}
with (base / 'results.csv').open(encoding='utf-8') as f:
    data = list(csv.DictReader(f))
pairs = {(r['geoid'], int(r['miles'])) for r in data}
if len(ids) != 50 or len(data) != 350 or pairs != {(g, m) for g in ids for m in radii}:
    raise ValueError('Expected one observation per city and radius')
rows = [r for r in data if int(r['miles']) == miles]
rows.sort(key=lambda r: (-int(r['place_ids']), r['city']))
print(f'{miles} miles, {len(rows)} cities')
print('Median places', median(int(r['place_ids']) for r in rows))
print('Median ZCTAs', median(int(r['zctas']) for r in rows))
print('Circles with out-of-state points', sum(int(r['places_outside_origin_state']) > 0 for r in rows))
for row in rows[:5]:
    print(row['city'], row['state'], row['place_ids'])
