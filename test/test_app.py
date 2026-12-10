from pathlib import Path

import pytest

from app import app


@pytest.fixture
def client():
    app.config.update(TESTING=True)
    with app.test_client() as test_client:
        yield test_client


def test_home_page_is_available(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Prédire le départ".encode("utf-8") in response.data


def test_valid_prediction_returns_json(client):
    response = client.post(
        "/predict",
        data={
            "Age": "42",
            "Account_Manager": "1",
            "Years": "7.22",
            "Num_Sites": "8",
        },
    )

    assert response.status_code == 200
    assert response.content_type == "application/json"
    assert response.get_json()["churn_prediction"] in (0, 1)


def test_missing_prediction_field_returns_bad_request(client):
    response = client.post(
        "/predict",
        data={"Age": "42", "Account_Manager": "1", "Years": "7.22"},
    )

    assert response.status_code == 400


def test_dockerfile_runs_gunicorn_on_port_5000():
    dockerfile = Path("Dockerfile").read_text(encoding="utf-8")

    assert "EXPOSE 5000" in dockerfile
    assert '"gunicorn"' in dockerfile
    assert "0.0.0.0:5000" in dockerfile
