"""Winter wheat weather risk for any DWD station, from one command.

Run from the repository folder, for example:

    python src/toolkit.py --station 05404
    python src/toolkit.py --station 3668 --first 1991 --last 2025

It downloads the station's daily record from DWD (or reuses the zip already
in data/raw/), cleans it, works out the four wheat indicators for every
season, compares two decades, and saves the tables to results/stations/<id>/.
"""

import argparse

import pandas as pd

from analyse import RESULTS_DIR, build_season_table, compare_decades
from bavaria import find_zip_names, get_station_zip
from get_data import RAW_DIR, load_and_clean

STATIONS_FILE = RESULTS_DIR / "bavaria_stations.csv"


def station_id(text):
    """Turn what the user typed into a 5-digit DWD station ID: '5404' -> '05404'."""
    if not text.isdigit() or len(text) > 5:
        raise argparse.ArgumentTypeError(f"'{text}' is not a DWD station ID (up to 5 digits, e.g. 05404)")
    return text.zfill(5)


def parse_args(argv=None):
    """Read the options typed after the script name."""
    parser = argparse.ArgumentParser(
        description="Frost, heat and drought risk for winter wheat at one DWD weather station."
    )
    parser.add_argument("--station", type=station_id, required=True,
                        help="DWD station ID, e.g. 05404 for Weihenstephan (Freising)")
    parser.add_argument("--first", type=int, default=1991, help="first season (harvest year), default 1991")
    parser.add_argument("--last", type=int, default=2025, help="last season (harvest year), default 2025")
    return parser.parse_args(argv)


def station_name(sid):
    """Look the name up in the Bavarian station list, if the station is in it."""
    if STATIONS_FILE.exists():
        stations = pd.read_csv(STATIONS_FILE, dtype={"station_id": str})
        match = stations[stations["station_id"] == sid]
        if len(match):
            return match["name"].iloc[0]
    return "name not in the Bavarian list"


def run(sid, first, last):
    """Download, clean, compute and save. Returns the folder the results went to."""
    zip_names = find_zip_names([sid])
    if sid not in zip_names:
        raise SystemExit(f"DWD has no daily (KL) history file for station {sid}.")
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    zip_path, how = get_station_zip(sid, zip_names[sid])
    print(f"Data: {zip_path.name} ({how})")

    df = load_and_clean(zip_path)
    table = build_season_table(df, first, last)
    comparison = compare_decades(table, early=(first, first + 9), late=(last - 9, last))

    out_dir = RESULTS_DIR / "stations" / sid
    out_dir.mkdir(parents=True, exist_ok=True)
    table.to_csv(out_dir / "season_indicators.csv")
    comparison.to_csv(out_dir / "decade_comparison.csv")

    print()
    print(comparison.to_string())
    print()
    print(f"Saved season_indicators.csv and decade_comparison.csv to {out_dir}")
    return out_dir


def main(argv=None):
    args = parse_args(argv)
    if args.last - args.first < 19:
        raise SystemExit("Choose at least 20 seasons, so the two 10-season decades don't overlap.")
    print(f"Station {args.station}: {station_name(args.station)}, seasons {args.first} to {args.last}")
    run(args.station, args.first, args.last)


if __name__ == "__main__":
    main()