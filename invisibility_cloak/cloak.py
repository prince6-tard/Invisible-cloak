#!/usr/bin/env python3
"""Harry Potter Invisibility Cloak — real-time chroma-keying with OpenCV."""

import cv2
import time

from utils import COLOURS, COLOUR_ORDER, build_mask, cleanup_mask, capture_background

WARMUP_SECONDS = 3
FRAME_W, FRAME_H = 640, 480


def main() -> None:
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_W)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_H)

    print(f"Warming up camera for {WARMUP_SECONDS}s — stand CLEAR of the frame…")
    start = time.time()
    while time.time() - start < WARMUP_SECONDS:
        cap.read()

    colour_idx = 0
    colour_key = COLOUR_ORDER[colour_idx]
    show_mask = False

    print("Capturing background — stay out of the shot!")
    background = capture_background(cap)
    print(f"Ready! Cloak colour: {COLOURS[colour_key]['name']}")

    while True:
        ok, frame = cap.read()
        if not ok:
            break
        frame = cv2.flip(frame, 1)

        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        raw_mask = build_mask(hsv, colour_key)
        mask = cleanup_mask(raw_mask)
        mask_inv = cv2.bitwise_not(mask)

        cloak_area = cv2.bitwise_and(background, background, mask=mask)
        visible_area = cv2.bitwise_and(frame, frame, mask=mask_inv)
        result = cv2.addWeighted(cloak_area, 1, visible_area, 1, 0)

        display = raw_mask if show_mask else result
        label = "Raw Mask" if show_mask else f"Cloak: {COLOURS[colour_key]['name']}"
        cv2.putText(
            display, label, (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2,
        )

        cv2.imshow("Invisibility Cloak", display)
        key = cv2.waitKey(1) & 0xFF

        if key in (ord("q"), 27):
            break
        elif key == ord(" "):
            print("Re-capturing background…")
            background = capture_background(cap)
        elif key == ord("c"):
            colour_idx = (colour_idx + 1) % len(COLOUR_ORDER)
            colour_key = COLOUR_ORDER[colour_idx]
            print(f"Switched to {COLOURS[colour_key]['name']}")
        elif key == ord("m"):
            show_mask = not show_mask
            print(f"Mask debug: {'ON' if show_mask else 'OFF'}")

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()