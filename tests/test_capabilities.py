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
    # Add a capability that should not match the filter to ensure filtering is applied.
    capabilities["_test_no_expert"] = {
        "description": "test",
        "practice_area": "Technology",
        "skill_levels": ["Emerging"],
        "certifications": [],
        "industry_verticals": [],
        "capacity": 0,
        "consultants": [],
    }

    try:
        response = client.get("/capabilities?skill_level=Expert")

        assert response.status_code == 200
        payload = response.json()
        assert "_test_no_expert" not in payload
    finally:
        capabilities.pop("_test_no_expert", None)

def test_capability_filter_excludes_unmatched_skill_levels():
    response = client.get("/capabilities?skill_level=Unknown")

    assert response.status_code == 200
    assert response.json() == {}
