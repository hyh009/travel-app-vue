from typing import Annotated

from fastapi import Query
from fastapi.testclient import TestClient

from app.core.errors import ErrorCode
from app.main import app
from app.schemas.places import PlacesQuery


@app.get("/__test/query")
def query_route(q: Annotated[PlacesQuery, Query()]):
    return q


def test_invalid_query_uses_error_format():
    res = TestClient(app).get("/__test/query?swLat=abc")
    assert res.status_code == 400
    error = res.json()["error"]
    assert error["code"] == ErrorCode.VALIDATION_FAILED
    assert set(error["details"]["fieldErrors"]) == {"swLat", "swLng", "neLat", "neLng"}
