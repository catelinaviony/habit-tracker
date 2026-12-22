import tracker

def test_add_habit(tmp_path, monkeypatch):
    test_file = tmp_path / "habits.json"

    monkeypatch.setattr(
        tracker,
        "load_habits",
        lambda: []
    )

    saved = []

    monkeypatch.setattr(
        tracker,
        "save_habits",
        lambda habits: saved.extend(habits)
    )

    result = tracker.add_habit("Study Japanese")

    assert result is True
    assert saved[0]["name"] == "Study Japanese"


def test_add_duplicate_habit(monkeypatch):
    existing = [
        {"name": "Exercise", "completed_dates": []}
    ]

    monkeypatch.setattr(
        tracker,
        "load_habits",
        lambda: existing
    )

    result = tracker.add_habit("exercise")

    assert result is False


def test_complete_habit(monkeypatch):
    habits = [
        {"name": "Reading", "completed_dates": []}
    ]

    monkeypatch.setattr(
        tracker,
        "load_habits",
        lambda: habits
    )

    monkeypatch.setattr(
        tracker,
        "save_habits",
        lambda updated: None
    )

    result = tracker.complete_habit(0)

    assert result is True
    assert len(habits[0]["completed_dates"]) == 1


def test_complete_invalid_habit(monkeypatch):
    monkeypatch.setattr(
        tracker,
        "load_habits",
        lambda: []
    )

    result = tracker.complete_habit(0)

    assert result is False


def test_delete_habit(monkeypatch):
    habits = [
        {"name": "Exercise", "completed_dates": []}
    ]

    monkeypatch.setattr(
        tracker,
        "load_habits",
        lambda: habits
    )

    monkeypatch.setattr(
        tracker,
        "save_habits",
        lambda updated: None
    )

    result = tracker.delete_habit(0)

    assert result is True
    assert len(habits) == 0
