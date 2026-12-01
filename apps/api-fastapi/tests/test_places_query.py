from app.schemas.places import PlacesQuery


def test_reads_each_corner_from_its_own_param():
    q = PlacesQuery(swLat=23, swLng=120, neLat=24, neLng=121)
    assert q.ne_lat == 24
    assert q.sw_lat == 23
    assert q.ne_lng == 121
    assert q.sw_lng == 120
