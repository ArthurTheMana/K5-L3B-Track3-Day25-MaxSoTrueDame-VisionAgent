
"""converter.py — quy đổi box thô của model về chuẩn DUY NHẤT của Lab 25:
[xmin, ymin, xmax, ymax] trong hệ 0–1000.

Coordinate convention measured using the live Qwen3-VL-4B endpoint.
"""

import math

# Measured from convention_probe.json
INFERRED_SCALE = "norm1000"
INFERRED_ORDER = "xyxy"


def to_standard_box(raw_box, img_w, img_h):
    """raw_box -> [xmin, ymin, xmax, ymax] in the 0–1000 system."""

    if not isinstance(raw_box, (list, tuple)) or len(raw_box) != 4:
        raise ValueError("Expected four coordinates.")

    if not all(
        isinstance(v, (int, float))
        and not isinstance(v, bool)
        and math.isfinite(v)
        for v in raw_box
    ):
        raise ValueError("Invalid coordinates.")

    if INFERRED_ORDER == "xyxy":
        x1, y1, x2, y2 = map(float, raw_box)
    elif INFERRED_ORDER == "yxyx":
        y1, x1, y2, x2 = map(float, raw_box)
    else:
        raise ValueError("Unknown coordinate order.")

    if INFERRED_SCALE == "relative01":
        x1 *= 1000
        y1 *= 1000
        x2 *= 1000
        y2 *= 1000

    elif INFERRED_SCALE == "absolute_pixels":
        if img_w <= 0 or img_h <= 0:
            raise ValueError("Invalid image dimensions.")

        x1 = x1 / img_w * 1000
        x2 = x2 / img_w * 1000
        y1 = y1 / img_h * 1000
        y2 = y2 / img_h * 1000

    elif INFERRED_SCALE != "norm1000":
        raise ValueError("Unknown coordinate scale.")

    xmin, xmax = sorted((x1, x2))
    ymin, ymax = sorted((y1, y2))

    return [
        round(max(0.0, min(1000.0, v)), 1)
        for v in (xmin, ymin, xmax, ymax)
    ]
