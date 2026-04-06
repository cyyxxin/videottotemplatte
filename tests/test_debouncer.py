from src.debouncer import debounce_speaker_ids

# removes short changes between speakers
def test_debounce_1():
    speaker_track_ids = ["A", "A", "A", "B", "A", "A", "A"]

    result = debounce_speaker_ids(speaker_track_ids, min_hold_frames=3)

    assert result == ["A", "A", "A", "A", "A", "A", "A"]

# changes speaker stably
def test_debounce_2():
    speaker_track_ids = ["A", "A", "A", "B", "B", "B", "B"]

    result = debounce_speaker_ids(speaker_track_ids, min_hold_frames=3)

    assert result == ["A", "A", "A", "B", "B", "B", "B"]

# ignores None
def test_debounce_3():
    speaker_track_ids = [None, None, "A", "A", "A"]

    result = debounce_speaker_ids(speaker_track_ids, min_hold_frames=3)

    assert result == [None, None, "A", "A", "A"]


def test_debounce_empty_input():
    assert debounce_speaker_ids([], min_hold_frames=3) == []