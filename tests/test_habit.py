from habit import Habit


def test_create_habit():
    habit = Habit("Study Japanese")

    assert habit.name == "Study Japanese"
    assert habit.completed_dates == []


def test_mark_completed():
    habit = Habit("Exercise")

    habit.mark_completed("2026-12-22")

    assert "2026-12-22" in habit.completed_dates


def test_is_completed():
    habit = Habit("Reading")

    habit.mark_completed("2026-12-22")

    assert habit.is_completed("2026-12-22") is True
    assert habit.is_completed("2026-12-23") is False
