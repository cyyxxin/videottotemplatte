Bug: The deadzone condition was abs(dx) > 0 and abs(dy) > 0. The crop moves when face is not exactly in crop center, causing the output to be jittery.
Fix: Updated condition to abs(dx) > dz_half_w and abs(dy) > dz_half_h: The crop only moves when face exits the dead zone.

Bug: Scene cuts and speaker switches were detected but the crop update still followed the normal dead zone logic. This caused delayed transitions instead of an immediate jump to the new speaker.
Fix: When should_snap is true, immediately update the crop position to the new face center, crop_cx, crop_cy = clamp_crop(face[0], face[1]), append it to per_frame, and skip the smoothing logic using continue.

Debouncer Design Decisions: 
The docstring spec said to replace short runs with the previous stable ID, which is what my initial implementation did. The original code only checked length and any run shorter than min_hold_frames was automatically merged into the previous speaker. My fix adds a second condition: only merge if both the previous and next speaker agree. If they differ, the short run is preserved as an actual switch regardless of its length.

Improvement:
Multiple faces: Current system assumes a single active speaker. I would extend the tracker to support multi-face scenarios by keeping multiple speakers in frame.
Target positioning: Current system moves the crop only enough to bring the face back inside the dead zone, which can result in slightly off-centre framing. I would update the logic to gradually recenter the crop after exiting the dead zone for more natural framing.