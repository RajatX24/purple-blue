from fastapi.testclient import TestClient

from main import app


def test_version():
    res = TestClient(app).get("/version")
    assert res.status_code == 201
    assert "version" in res.json()
