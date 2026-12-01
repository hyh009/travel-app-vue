from typing import Annotated

from fastapi import Query
from fastapi.testclient import TestClient

from app.main import app
from app.schemas.places import PlacesQuery


@app.get("/__test/query")
def query_route(q: Annotated[PlacesQuery, Query()]):
    return q


def test_invalid_query_uses_error_format():
    res = TestClient(app).get("/__test/query?swLat=abc")
    assert res.status_code == 400
    assert res.json() == {
        "error": {"code": "VALIDATION_FAILED", "message": "Invalid input"}
    }
