import sys
from pathlib import Path

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from app import app, capabilities


client = TestClient(app)


def test_get_capabilities():
    response = client.get("/capabilities")

    assert response.status_code == 200
    assert response.json() == capabilities


def test_capability_filter_implementation():
    response = client.get("/capabilities?skill_level=Expert")

    assert response.status_code == 200
    assert response.json() == capabilities


def test_capability_filter_excludes_unmatched_skill_levels():
    response = client.get("/capabilities?skill_level=Unknown")

    assert response.status_code == 200
    assert response.json() == {}
