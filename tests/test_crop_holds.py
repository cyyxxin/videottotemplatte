from src.tracker import track_face_crop

def test_crop_holds():
    face_bbox_timeline = [
        (910, 390, 1010, 490),
        (930, 390, 1030, 490),
        (950, 390, 1050, 490),
    ]

    compressed, scene_cut_frames = track_face_crop(
        face_bbox_timeline = face_bbox_timeline,
    )

    assert scene_cut_frames == []
    assert len(compressed) == 1

    crop_x, crop_y, frame_count = compressed[0]
    assert frame_count == 3