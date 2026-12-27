"""Tests for the map layers, using tiny made-up tables with a known answer."""

import pandas as pd

from make_map_layers import add_pattern, keep_bavaria, to_geojson


def test_pattern_marks_the_top_third():
    change = pd.DataFrame({
        "heat_days_change": [9.0, 9.0, 1.0, 1.0, 1.0, 1.0, None],
        "dry_spell_change": [9.0, 1.0, 9.0, 1.0, 1.0, 1.0, 9.0],
    })
    assert list(add_pattern(change)["pattern"]) == [
        "Both", "Heat only", "Drought only", "Neither", "Neither", "Neither", "Not enough data",
    ]


def test_geojson_is_lon_first_and_keeps_station_zeros():
    table = pd.DataFrame({"station_id": ["00073"], "lat": [48.6], "lon": [13.1], "gdd_change": [None]})
    feature = to_geojson(table)["features"][0]
    assert feature["geometry"]["coordinates"] == [13.1, 48.6]
    assert feature["properties"] == {"station_id": "00073", "gdd_change": None}


def test_keep_bavaria_drops_other_regions_and_extra_columns():
    europe = {"features": [
        {"properties": {"NUTS_ID": code, "NUTS_NAME": "x", "LEVL_CODE": 2}} for code in ["DE21", "DE11", "AT12"]
    ]}
    kept = keep_bavaria(europe)["features"]
    assert [f["properties"] for f in kept] == [{"NUTS_ID": "DE21", "NUTS_NAME": "x"}]
