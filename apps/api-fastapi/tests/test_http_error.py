from fastapi.testclient import TestClient

from app.core.errors import ErrorCode, HttpError
from app.main import app


@app.get("/__test/place-missing")
def place_missing():
    raise HttpError(ErrorCode.PLACE_NOT_FOUND)


@app.get("/__test/with-details")
def with_details():
    raise HttpError(ErrorCode.VALIDATION_FAILED, {"field": "q"})


client = TestClient(app)


def test_http_error_becomes_error_format():
    res = client.get("/__test/place-missing")
    assert res.status_code == 404
    assert res.json() == {
        "error": {"code": "PLACE_NOT_FOUND", "message": "Place not found"}
    }


def test_http_error_with_details():
    res = client.get("/__test/with-details")
    assert res.status_code == 400
    assert res.json()["error"]["details"] == {"field": "q"}
