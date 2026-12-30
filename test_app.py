import os
from app import app


def test_health_endpoint():
    os.environ["LAB_ID"] = "aluno-8189"
    client = app.test_client()
    resp = client.get("/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"
    assert data["service"] == "api-lab1-aluno-8189"
    assert data["stateless"] is True