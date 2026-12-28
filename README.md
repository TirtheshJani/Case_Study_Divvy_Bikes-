# Divvy bikes: how Chicago rode in 2023

A one-page Tableau dashboard of 4,331,707 Divvy bike-share trips from 2023. It compares how annual members and casual riders use the system, to help decide how to turn more casual riders into members.

Status: finished case study, February 2024.

Write-up: https://tirtheshjani.com/projects/divvy-bikeshare-case-study

See it: [interactive dashboard on Tableau Public](https://public.tableau.com/views/DivvyBikes_17079314381930/DivvyaYearinReview2023), or the one-page export in this repository, [Divvy a Year in Review 2023.pdf](Divvy%20a%20Year%20in%20Review%202023.pdf).

## What it shows

- Annual members made 60% of the 4,331,707 trips.
- Most rides are short. The two largest bubbles on the trip-length chart, one for each rider group, are both labelled "0:15 Minutes". They hold 48.97% and 20.23% of trips.
- Riding peaks in August and is lowest in winter.
- Saturday has the tallest bar for average daily trips. Of the two rider groups, the larger one rides most from Tuesday to Thursday, and the smaller one rides most on Saturday.

The PDF has no colour key. The larger group (red) is most likely the members, since they made most of the trips. The dashboard also covers rides by hour, the balance of supply and demand by hour, and a map of the most popular destination stations.

## Recommendations

1. Offer casual riders a membership that shows what frequent riders would save.
2. Run weekend offers, such as guided routes, when casual riding is highest.
3. Match bikes and docks to the hours and stations with the most demand.

These are suggestions from the patterns above. None of them has been tried or measured.

## How it was made

The source is Divvy's public trip data: one row per ride, with start and end times, stations and rider type. I checked it for missing and wrong values with Python and pandas, then built the dashboard in Tableau.

## What is where

```
Divvy a Year in Review 2023.pdf   the dashboard, one page
LICENSE                           MIT
```

There is nothing to install. The trip data, the notebooks and the Tableau workbook are not in this repository, so the figures can be read here but not recalculated.

## Data and licence

Trip data comes from Divvy, Chicago's bike-share system, and keeps Divvy's own data terms. Map: © Mapbox, © OpenStreetMap. This repository is MIT, see [LICENSE](LICENSE).
