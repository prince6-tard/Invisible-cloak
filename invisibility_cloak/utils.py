"""HSV colour presets and mask helpers for the invisibility cloak."""

import cv2
import numpy as np

COLOURS = {
    "red": {
        "name": "Red",
        "ranges": [
            (np.array([0, 120, 70]), np.array([10, 255, 255])),
            (np.array([160, 120, 70]), np.array([179, 255, 255])),
        ],
    },
    "green": {
        "name": "Green",
        "ranges": [
            (np.array([40, 40, 40]), np.array([80, 255, 255])),
        ],
    },
    "blue": {
        "name": "Blue",
        "ranges": [
            (np.array([100, 150, 50]), np.array([140, 255, 255])),
        ],
    },
}

COLOUR_ORDER = ["red", "green", "blue"]


def build_mask(hsv_frame: np.ndarray, colour_key: str) -> np.ndarray:
    """Create a binary mask from HSV frame for the given colour key."""
    preset = COLOURS[colour_key]
    mask = None
    for lower, upper in preset["ranges"]:
        part = cv2.inRange(hsv_frame, lower, upper)
        mask = part if mask is None else cv2.bitwise_or(mask, part)
    return mask


def cleanup_mask(mask: np.ndarray, kernel_size: int = 3) -> np.ndarray:
    """Apply morphological open + dilate to clean a binary mask."""
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.morphologyEx(mask, cv2.MORPH_DILATE, kernel)
    return mask


def capture_background(cap: object, num_frames: int = 30) -> np.ndarray:
    """Average *num_frames* frames from *cap* to produce a noise-free background."""
    frames: list[np.ndarray] = []
    for _ in range(num_frames):
        ok, frame = cap.read()
        if not ok:
            continue
        frames.append(frame)
    return np.mean(frames, axis=0).astype(np.uint8)