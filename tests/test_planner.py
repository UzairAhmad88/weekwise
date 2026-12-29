import pytest
from app import app
from study_planner import distribute


@pytest.fixture
def client():
    return app.test_client()


def form(**changes):
    data = dict(subject=["Databases", "AI"], sessions=["3", "2"], days="5", minutes="25")
    data.update(changes)
    return data


def test_example(client):
    result = client.get("/study-planner")
    assert result.status_code == 200
    assert b"Example week" in result.data and b"6h 45m" in result.data
    assert result.headers["Cache-Control"] == "no-store"
    assert client.get("/study-planner/static/weekwise.css").status_code == 200
    assert client.get("/study-planner/static/weekwise.js").status_code == 200


def test_custom(client):
    reply = client.post("/study-planner", data=form())
    assert reply.status_code == 200
    assert b"2h 5m" in reply.data and b"Your week" in reply.data
    assert b"Cloud Computing" not in reply.data
    assert b"Databases" not in client.get("/study-planner").data


@pytest.mark.parametrize("days", [5, 6, 7])
def test_keeps_totals_and_balances_days(days):
    courses = [("A", 10), ("B", 4), ("C", 2)]
    week = distribute(courses, days)
    sizes = [len(day) for day in week]
    assert len(week) == days and max(sizes) - min(sizes) <= 1
    for name, n in courses:
        assert sum(label == name for day in week for _, label in day) == n


@pytest.mark.parametrize("bad", [
    {"sessions": ["0", "5"]}, {"sessions": ["11", "2"]}, {"days": "1"},
    {"minutes": "0"}, {"subject": ["AI", " ai "]}, {"subject": [" ", "AI"]},
    {"subject": ["A" * 41, "AI"]}, {"sessions": ["1"]}, {"subject": ["A"] * 7, "sessions": ["1"] * 7},
])
def test_invalid(client, bad):
    response = client.post("/study-planner", data=form(**bad))
    assert response.status_code == 400 and b'role="alert"' in response.data


def test_subject_text_is_escaped(client):
    reply = client.post("/study-planner", data=form(subject=["<b>AI</b>", "Cloud"]))
    assert b"&lt;b&gt;AI&lt;/b&gt;" in reply.data and b"<b>AI</b>" not in reply.data


def test_health_check(client):
    assert client.get("/health").get_json() == {"status": "ok"}

