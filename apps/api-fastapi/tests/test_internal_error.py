from fastapi.testclient import TestClient

from app.main import app


@app.get("/__test/boom")
def boom():
    raise KeyError("secret-internal-detail")


def test_unexpected_error_hides_details():
    client = TestClient(app, raise_server_exceptions=False)
    res = client.get("/__test/boom")
    assert res.status_code == 500
    assert res.json() == {
        "error": {"code": "INTERNAL_ERROR", "message": "Internal server error"}
    }
    assert "secret-internal-detail" not in res.text
