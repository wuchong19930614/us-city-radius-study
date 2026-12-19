# Places within a radius of 50 U.S. cities

Compare seven straight-line distances from 5 to 50 miles. Each observation counts U.S. incorporated place and ZIP Code Tabulation Area (ZCTA) reference points inside a circle. The data measure point locations. They do not estimate driving times, population coverage or full municipal footprints.

[Interactive study and methods](https://quickwhere.com/research/cities-within-25-miles/) · [Open Radius Map](https://quickwhere.com/radius-map/)

## Reproduce the summary

Run `python3 summarize.py` from this directory. The example requires only the Python standard library and checks all 350 city-radius combinations. Try another distance with `python3 summarize.py 10`.

## Files

- results.csv has one record per city and radius. Keep geoid as a seven-character string. lat and lon are Census internal points in decimal degrees. miles is the radius. place_ids counts distinct incorporated place IDs including the origin. other_place_ids excludes it. zctas counts 2020 ZCTA reference points. states_with_places is a pipe-separated list of state or district abbreviations. places_outside_origin_state counts records outside the home state or DC.
- sample.csv lists city, state, GEOID, July 2025 population and population rank. Join on geoid. Indianapolis, Nashville and Louisville use Census balance records.
- origin-bounds.csv gives conservative lower and upper bounds for a 25-mile count if the origin moves by up to one mile while destinations stay fixed. The bounds include the origin ID. They are geometric limits, not confidence intervals.

## Sources and method

QuickWhere, December 2026. The 50-city selection uses [U.S. Census Bureau population estimates](https://www.census.gov/data/tables/time-series/demo/popest/2020s-total-cities-and-towns.html) checked against the top 15 table, [QuickFacts](https://www.census.gov/quickfacts/) and [CensusEasy](https://censuseasy.com/rankings/largest-population-cities). Geography comes from [Census TIGERweb](https://tigerweb.geo.census.gov/tigerweb/) internal points for 19,729 incorporated places and 33,791 ZCTAs. Coordinates use four decimal places. Great-circle distance uses an Earth radius of 6,371,008.8 m. Round distance to the nearest meter before comparing inclusively with miles × 1,609.344. States differ in incorporation practices. ZCTAs approximate ZIP Codes. A Census internal point can be far from downtown.

## Reuse

The three CSVs and standalone Python example are dedicated to the public domain under [CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). See [LICENSE](LICENSE). No attribution is required. If you cite the study, please include the radius and origin coordinates.
