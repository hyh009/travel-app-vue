from app.schemas.places import PlaceSummary


def test_summary_uses_camel_case_in_json():
    place = PlaceSummary(
        id="a1",
        name="阿里山",
        city="嘉義縣",
        town="阿里山鄉",
        lat=23.5,
        lng=120.8,
        isFree=None,
        isFavorite=False,
    )
    data = place.model_dump(by_alias=True)
    assert data["isFree"] is None
    assert data["isFavorite"] is False
