"""Recompute the figures in the README from Divvy's public 2023 trip files.

    pip install pandas
    python recompute.py            # downloads about 200 MB into ./data

Prints counts, trip lengths, monthly and hourly patterns, station share and
the effect of rain (daily rainfall at O'Hare airport, NOAA GHCN-Daily).
"""

from __future__ import annotations

import sys
import urllib.request
import zipfile
from pathlib import Path

import pandas as pd

TRIPS = "https://divvy-tripdata.s3.amazonaws.com/2023{:02d}-divvy-tripdata.zip"
WEATHER = "https://noaa-ghcn-pds.s3.amazonaws.com/csv/by_station/USW00094846.csv"
COLUMNS = [
    "started_at", "ended_at", "start_station_name", "start_station_id",
    "end_station_name", "end_station_id", "end_lat", "end_lng", "member_casual",
    "rideable_type",
]


def fetch(url: str, path: Path) -> Path:
    if not path.exists():
        path.parent.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(url, path)
    return path


def load_month(path: Path) -> pd.DataFrame:
    with zipfile.ZipFile(path) as archive:
        name = next(n for n in archive.namelist() if n.endswith(".csv") and not n.startswith("__MACOSX"))
        with archive.open(name) as file:
            return pd.read_csv(file, usecols=COLUMNS, parse_dates=["started_at", "ended_at"])


def load_trips(folder: Path) -> pd.DataFrame:
    paths = [fetch(TRIPS.format(m), folder / f"2023{m:02d}.zip") for m in range(1, 13)]
    return pd.concat([load_month(p) for p in paths], ignore_index=True)


def load_weather(folder: Path) -> pd.DataFrame:
    raw = pd.read_csv(fetch(WEATHER, folder / "ohare.csv"), usecols=["DATE", "ELEMENT", "DATA_VALUE"])
    raw = raw[raw["DATE"].between(20230101, 20231231) & raw["ELEMENT"].isin(["PRCP", "TMAX"])]
    days = raw.pivot(index="DATE", columns="ELEMENT", values="DATA_VALUE") / 10  # tenths of mm and C
    days.index = pd.to_datetime(days.index.astype(str))
    return days


def main(folder: Path) -> None:
    raw = load_trips(folder)
    print(f"rows in the public files        {len(raw):,}")
    trips = raw.dropna().copy()
    print(f"rows with every field filled in {len(trips):,}")
    left_out = raw[raw.isna().any(axis=1)]
    print("bikes in the rows left out\n", left_out["rideable_type"].value_counts(normalize=True).round(3))
    print("\nshare of trips by rider, complete rows\n", trips["member_casual"].value_counts(normalize=True).round(4))
    print("\nshare of trips by rider, all rows\n", raw["member_casual"].value_counts(normalize=True).round(4))

    trips["minutes"] = (trips["ended_at"] - trips["started_at"]).dt.total_seconds() / 60
    print("\nunder 1 minute", int((trips["minutes"] < 1).sum()), " over 24 hours", int((trips["minutes"] > 1440).sum()))
    clean = trips[trips["minutes"].between(1, 1440)]
    print("\nminutes per trip, 1 minute to 24 hours\n", clean.groupby("member_casual")["minutes"].agg(["count", "mean", "median"]).round(1))
    print("mean without the clip\n", trips.groupby("member_casual")["minutes"].mean().round(1))

    by_month = clean.groupby([clean["started_at"].dt.month, "member_casual"]).size().unstack()
    by_month["all"] = by_month.sum(axis=1)
    print("\ntrips by month\n", by_month)
    print("August over January\n", (by_month.loc[8] / by_month.loc[1]).round(1))

    day = clean["started_at"].dt.dayofweek
    print("\naverage trips per weekday (0 = Monday)\n", (clean.groupby([day, "member_casual"]).size().unstack() / 52).round(0))
    print("\nshare of trips at the weekend\n", (day >= 5).groupby(clean["member_casual"]).mean().round(3))
    week = clean[day < 5]
    print("\nweekday trips by hour\n", week.groupby([week["started_at"].dt.hour, "member_casual"]).size().unstack())
    end = clean[day >= 5]
    print("\nweekend trips by hour\n", end.groupby([end["started_at"].dt.hour, "member_casual"]).size().unstack())

    starts = clean["start_station_name"].value_counts()
    top = starts.head(round(len(starts) * 0.2)).sum() / starts.sum()
    print(f"\n{len(starts):,} start stations; the busiest fifth start {top:.1%} of trips; "
          f"{(starts / 365 < 5).mean():.1%} average fewer than 5 a day")
    for rider, group in clean.groupby("member_casual"):
        print("\nbusiest start stations,", rider, "\n", group["start_station_name"].value_counts().head(8))

    weather = load_weather(folder)
    daily = clean.groupby([clean["started_at"].dt.normalize(), "member_casual"]).size().unstack().join(weather)
    daily["month"] = daily.index.month
    daily["wet"] = daily["PRCP"] >= 10
    dry = daily[daily["PRCP"] == 0].groupby("month")[["casual", "member"]].mean()
    wet = daily[daily["wet"]]
    ratio = wet[["casual", "member"]] / dry.loc[wet["month"]].to_numpy()
    print(f"\n{len(wet)} days with 10 mm of rain or more, against dry days in the same month\n", (ratio.mean() - 1).round(2))
    bands = pd.cut(daily["TMAX"], [-30, 0, 5, 10, 15, 20, 25, 30, 45])
    print("\naverage trips a day by the day's high, C\n", daily.groupby(bands, observed=True)[["casual", "member"]].agg(["mean"]).round(0).assign(days=daily.groupby(bands, observed=True).size()))


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else Path("data"))
