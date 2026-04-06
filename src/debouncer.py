"""
Speaker ID debouncing for stable camera tracking.

Removes rapid speaker-ID bounces that cause jarring crop window snaps.
"""


def debounce_speaker_ids(speaker_track_ids, min_hold_frames=15):
    """
    Remove rapid speaker-ID bounces shorter than min_hold_frames.

    Speaker detection sometimes flickers the active-speaker label during
    crosstalk or brief classification uncertainty, producing 1-10 frame
    segments that cause jarring rapid-fire crop snaps. This pre-filter
    replaces those short segments with the surrounding stable speaker ID
    so the downstream dead-zone tracker never sees them.

    Algorithm:
      1. Run-length encode the raw IDs into (track_id, start, length) runs.
      2. For any run shorter than min_hold_frames, replace it with the
         previous stable run's ID (or the next stable run if it's the first).
      3. Expand back to a per-frame list.

    Args:
        speaker_track_ids: Per-frame list of speaker IDs (int or None).
            None means no speaker detected at that frame.
        min_hold_frames: Minimum frames a speaker must hold to be "stable".

    Returns:
        Same-length list with short flicker runs replaced by nearest stable ID.
        None segments are never modified.

    Examples:
        >>> debounce_speaker_ids([0]*50 + [1]*3 + [0]*50, min_hold_frames=10)
        [0]*103  # The 3-frame speaker-1 segment is replaced by speaker 0

        >>> debounce_speaker_ids([None]*10 + [0]*50, min_hold_frames=15)
        [None]*10 + [0]*50  # None segments are untouched
    """
    # raise NotImplementedError("TODO: Implement this function — see docstring for spec")

    if not speaker_track_ids:
        return []

    runs = []
    curr_id = speaker_track_ids[0]
    start = 0
    for i, track_id in enumerate(speaker_track_ids[1:], 1):
        if track_id != curr_id:
            runs.append({"id": curr_id, "start": start, "len": i - start})
            curr_id = track_id
            start = i
    runs.append({"id": curr_id, "start": start, "len": len(speaker_track_ids) - start})

    debounced = list(speaker_track_ids)
    
    for i, r in enumerate(runs):
        if r["id"] is None or r["len"] >= min_hold_frames:
            continue

        prev_id = None
        for j in range(i - 1, -1, -1):
            if runs[j]["id"] is not None:
                prev_id = runs[j]["id"]
                break

        next_id = None
        for j in range(i + 1, len(runs)):
            if runs[j]["id"] is not None:
                next_id = runs[j]["id"]
                break

        if prev_id == next_id and prev_id is not None:
            for f in range(r["start"], r["start"] + r["len"]):
                debounced[f] = prev_id

    return debounced
