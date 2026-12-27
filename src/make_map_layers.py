"""Make the two map layers that the QGIS project uses.

Run from the repository folder:  python src/make_map_layers.py

1. results/bavaria_map_stations.geojson
   One point per station, from results/bavaria_change.csv, with a "pattern"
   that says whether June heat, spring drought, both or neither rose strongly.
2. data/processed/bavaria_districts.geojson
   The seven Bavarian districts (Regierungsbezirke), cut out of the Eurostat
   GISCO file for all of Europe. This file is not stored in the repository.

"Strongly" means the top third of the stations that have a value for BOTH
indicators. It is a ranking inside Bavaria, not a damage threshold for wheat.
"""

import json
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
CHANGE_CSV = ROOT / "results" / "bavaria_change.csv"
STATIONS_OUT = ROOT / "results" / "bavaria_map_stations.geojson"
DISTRICTS_OUT = ROOT / "data" / "processed" / "bavaria_districts.geojson"

# NUTS 2024, level 2 (in Germany: Regierungsbezirke), scale 1:1 million, lat/lon
DISTRICTS_URL = (
    "https://gisco-services.ec.europa.eu/distribution/v2/nuts/geojson/"
    "NUTS_RG_01M_2024_4326_LEVL_2.geojson"
)
BAVARIA_CODE = "DE2"  # every Bavarian NUTS code starts with DE2
STRONG_SHARE = 2 / 3  # a strong rise is above this quantile, so the top third


def add_pattern(change):
    """Add a "pattern" column: Both, Heat only, Drought only, Neither or Not enough data."""
    heat, dry = change["heat_days_change"], change["dry_spell_change"]
    usable = heat.notna() & dry.notna()
    strong_heat = heat > heat[usable].quantile(STRONG_SHARE)
    strong_dry = dry > dry[usable].quantile(STRONG_SHARE)

    out = change.copy()
    out["pattern"] = "Neither"
    out.loc[strong_heat, "pattern"] = "Heat only"
    out.loc[strong_dry, "pattern"] = "Drought only"
    out.loc[strong_heat & strong_dry, "pattern"] = "Both"
    out.loc[~usable, "pattern"] = "Not enough data"
    return out


def to_geojson(stations):
    """Turn the station table into GeoJSON points. Empty values become null."""
    features = []
    for row in stations.to_dict("records"):
        lon, lat = row.pop("lon"), row.pop("lat")
        properties = {key: (None if pd.isna(value) else value) for key, value in row.items()}
        features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [lon, lat]},  # GeoJSON wants lon first
            "properties": properties,
        })
    return {"type": "FeatureCollection", "features": features}


def keep_bavaria(europe):
    """Keep the features whose NUTS code starts with DE2, with only their code and name."""
    features = []
    for feature in europe["features"]:
        code, name = feature["properties"]["NUTS_ID"], feature["properties"]["NUTS_NAME"]
        if code.startswith(BAVARIA_CODE):
            features.append({**feature, "properties": {"NUTS_ID": code, "NUTS_NAME": name}})
    return {"type": "FeatureCollection", "features": features}


def save_json(data, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    print(f"Saved {len(data['features'])} features to {path.relative_to(ROOT)}")


def main():
    # station_id is text: read as a number, 00073 would become 73
    change = pd.read_csv(CHANGE_CSV, dtype={"station_id": str})
    stations = add_pattern(change)
    save_json(to_geojson(stations), STATIONS_OUT)
    print(stations["pattern"].value_counts().to_string())

    with urllib.request.urlopen(DISTRICTS_URL, timeout=120) as response:
        europe = json.load(response)
    districts = keep_bavaria(europe)
    if len(districts["features"]) != 7:
        raise ValueError(f"Expected 7 Bavarian districts, got {len(districts['features'])}")
    save_json(districts, DISTRICTS_OUT)


if __name__ == "__main__":
    main()
