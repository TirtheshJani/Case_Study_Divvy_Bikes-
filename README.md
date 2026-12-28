# Divvy bikes: how Chicago rode in 2023

A one-page Tableau dashboard of 4,331,707 Divvy bike-share trips from 2023. It compares how annual members and casual riders use the system, to help decide how to turn more casual riders into members.

Status: finished case study, February 2024.

Write-up: https://tirtheshjani.com/projects/divvy-bikeshare-case-study

See it: [interactive dashboard on Tableau Public](https://public.tableau.com/views/DivvyBikes_17079314381930/DivvyaYearinReview2023), or the one-page export in this repository, [Divvy a Year in Review 2023.pdf](Divvy%20a%20Year%20in%20Review%202023.pdf).

## What it shows

- Annual members made about 65% of the 4,331,707 trips. (The dashboard's summary says 60%. A recount in December 2026 gives 64.6%.)
- Members ride for 12 minutes on average, casual riders for 23.
- Members ride most from Tuesday to Thursday, with peaks at 8 AM and 5 PM. Casual riders ride most on Saturday.
- August has about four times as many rides as January.

The 4,331,707 trips are the ones with every field filled in. Divvy's files hold 5,719,877 for 2023. Nearly all of the rest are electric bikes with no station recorded at one or both ends, so the dashboard under-counts them.

In the PDF, red is members and black is casual riders. The dashboard also covers rides by hour, the balance of supply and demand by hour, and a map of the most popular destination stations.

## Recommendations

1. Offer casual riders a membership that shows what frequent riders would save.
2. Run weekend offers, such as guided routes, when casual riding is highest.
3. Match bikes and docks to the hours and stations with the most demand.

These are suggestions from the patterns above. None of them has been tried or measured.

## How it was made

The source is Divvy's public trip data: one row per ride, with start and end times, stations and rider type. I checked it for missing and wrong values with Python and pandas, then built the dashboard in Tableau.

To recount the figures above from the public files (about 200 MB of downloads):

```bash
pip install pandas
python recompute.py
```

It also prints station share and the effect of rain, using daily weather from O'Hare airport.

## What is where

```
Divvy a Year in Review 2023.pdf   the dashboard, one page
recompute.py                      recounts the figures from the public files
LICENSE                           MIT
```

The original notebooks and the Tableau workbook are not in this repository.

## Data and licence

Trip data comes from Divvy, Chicago's bike-share system, and keeps Divvy's own data terms. Weather is from NOAA's GHCN-Daily records. Map: © Mapbox, © OpenStreetMap. This repository is MIT, see [LICENSE](LICENSE).
