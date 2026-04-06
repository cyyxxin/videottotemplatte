from src.tracker import track_face_crop

def test_speaker_switch_snaps_immediately():
    face_bbox_timeline = [
        (250, 100, 350, 200),
        (250, 100, 350, 200),
        (20, 100, 120, 200),
    ]
    speaker_track_ids = ["A", "A", "B"]

    compressed, scene_cuts = track_face_crop(
        face_bbox_timeline = face_bbox_timeline,
        speaker_track_ids = speaker_track_ids,
        min_speaker_hold_frames = 0,
    )

    assert scene_cuts == [2]
    assert len(compressed) >= 2