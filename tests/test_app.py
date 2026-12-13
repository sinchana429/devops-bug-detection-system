import pytest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app import app, get_db_connection, create_table


@pytest.fixture
def client():
    app.config["TESTING"] = True

    create_table()

    conn = get_db_connection()
    conn.execute("DELETE FROM bugs")
    conn.commit()
    conn.close()

    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200


def test_report_bug(client):
    response = client.post("/report", data={
        "title": "Login button not working",
        "description": "Login button does not respond",
        "category": "Functional",
        "severity": "High"
    })

    assert response.status_code == 302

    conn = get_db_connection()
    bug = conn.execute("SELECT * FROM bugs").fetchone()
    conn.close()

    assert bug is not None
    assert bug["title"] == "Login button not working"


def test_update_bug(client):
    client.post("/report", data={
        "title": "Test Bug",
        "description": "Testing status update",
        "category": "UI",
        "severity": "Medium"
    })

    conn = get_db_connection()
    bug = conn.execute("SELECT * FROM bugs").fetchone()
    bug_id = bug["id"]
    conn.close()

    client.post(f"/update/{bug_id}", data={
        "status": "Resolved"
    })

    conn = get_db_connection()
    bug = conn.execute(
        "SELECT * FROM bugs WHERE id = ?", (bug_id,)
    ).fetchone()
    conn.close()

    assert bug["status"] == "Resolved"


def test_delete_bug(client):
    client.post("/report", data={
        "title": "Delete Test",
        "description": "Testing deletion",
        "category": "UI",
        "severity": "Low"
    })

    conn = get_db_connection()
    bug = conn.execute("SELECT * FROM bugs").fetchone()
    bug_id = bug["id"]
    conn.close()

    client.post(f"/delete/{bug_id}")

    conn = get_db_connection()
    bug = conn.execute(
        "SELECT * FROM bugs WHERE id = ?", (bug_id,)
    ).fetchone()
    conn.close()

    assert bug is None