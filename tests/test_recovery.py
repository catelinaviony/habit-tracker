import pytest

import storage


def test_missing_file_recovery(tmp_path, monkeypatch):
    test_file = tmp_path / "habits.json"
    monkeypatch.setattr(storage, "DATA_FILE", str(test_file))

    result = storage.load_habits()

    assert result == []


def test_corrupted_file_recovery(tmp_path, monkeypatch):
    test_file = tmp_path / "habits.json"
    test_file.write_text("{invalid json")

    monkeypatch.setattr(storage, "DATA_FILE", str(test_file))

    with pytest.raises(ValueError, match="corrupted"):
        storage.load_habits()

    # Original corrupted data must remain untouched
    assert test_file.read_text() == "{invalid json"


def test_invalid_data_structure(tmp_path, monkeypatch):
    test_file = tmp_path / "habits.json"
    test_file.write_text('{"habit": "exercise"}')

    monkeypatch.setattr(storage, "DATA_FILE", str(test_file))

    with pytest.raises(ValueError, match="expected a list"):
        storage.load_habits()