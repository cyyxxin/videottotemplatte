Bug: The deadzone condition was abs(dx) > 0 and abs(dy) > 0. The crop moves when face is not exactly in crop center, causing the output to be jittery.
Fix: Updated condition to abs(dx) > dz_half_w and abs(dy) > dz_half_h: The crop only moves when face is on the deadzone edge.

Bug: Scene cuts and speaker switches were detected but the crop update still followed the normal dead-zone logic. This caused delayed transitions instead of an immediate jump to the new speaker.
Fix: When should_snap is true, immediately update the crop position to the new face center, crop_cx, crop_cy = clamp_crop(face[0], face[1]), append it to per_frame, and skip the smoothing logic using continue.

Debouncer Design Decisions: 
The docstring spec said to replace short runs with the previous stable ID, which is what my initial implementation did. The original code only checked length and any run shorter than min_hold_frames was automatically merged into the previous speaker. My fix adds a second condition: only merge if both the previous and next speaker agree. If they differ, the short run is preserved as an actual switch regardless of its length.

What I Would Improve Given More Time:
Multiple faces: The tracker assumes one face per frame. If two faces are detected, the bounding box data doesn't indicate which one to track. The speaker track ID tells you who is talking but not where their face is in the frame.
Snap easing: When the speaker switches, the crop jumps instantly to the new face. A short smooth transition over a few frames would look less jarring, like a camera pan rather than a hard cut.