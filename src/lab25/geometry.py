"""Hình học box & thống kê. Hệ chuẩn duy nhất: [xmin, ymin, xmax, ymax] trong 0–1000."""
from __future__ import annotations

import math

from .constants import ABSTAIN_REASONS, BOX_AREA_MAX, BOX_AREA_MIN, DECISIONS


def iou(box_a, box_b) -> float:
    """IoU của 2 box [xmin, ymin, xmax, ymax] (cùng hệ toạ độ).

    - Trả 0.0 nếu một trong hai box là None / rỗng / suy biến (diện tích 0).
    - Kết quả nằm trong [0, 1].
    """
    # TODO(student): implement theo docstring ở trên.
    def valid(box):
        return (isinstance(box, (list, tuple)) and len(box) == 4
                and all(isinstance(v, (int, float)) and not isinstance(v, bool)
                        and math.isfinite(v) for v in box)
                and box[0] < box[2] and box[1] < box[3])

    if not valid(box_a) or not valid(box_b):
        return 0.0

    ax1, ay1, ax2, ay2 = box_a
    bx1, by1, bx2, by2 = box_b

    intersection = (max(0, min(ax2, bx2) - max(ax1, bx1))
                    * max(0, min(ay2, by2) - max(ay1, by1)))

    area_a = (ax2 - ax1) * (ay2 - ay1)
    area_b = (bx2 - bx1) * (by2 - by1)
    union = area_a + area_b - intersection

    return intersection / union if union > 0 else 0.0


def box_area_ratio(box) -> float:
    """Tỉ lệ diện tích box (0–1000) so với toàn ảnh."""
    x1, y1, x2, y2 = map(float, box)
    return max(0.0, x2 - x1) * max(0.0, y2 - y1) / 1_000_000.0



def box_errors(box) -> list[str]:
    """Danh sách lỗi của một box chuẩn 0–1000 (rỗng = hợp lệ).

    Quy tắc (theo đề, Bước 5 – quy tắc 2):
      * đúng 4 số (int/float, không phải bool, không NaN)
      * 0 <= xmin < xmax <= 1000 và 0 <= ymin < ymax <= 1000
      * BOX_AREA_MIN < area_ratio < BOX_AREA_MAX
    """
    # TODO(student): implement theo docstring ở trên.

    errors: list[str] = []

    # Rule 1: Validate the box structure.
    if not isinstance(box, (list, tuple)) or len(box) != 4:
        return ["Box must contain exactly four coordinates."]

    # Rule 2: Validate coordinate types and values.
    for value in box:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return ["Box coordinates must be numeric."]

        if not math.isfinite(value):
            return ["Box coordinates must be finite."]

    xmin, ymin, xmax, ymax = box

    # Rule 3 and 4: Validate boundaries and coordinate order.
    if not (0 <= xmin < xmax <= 1000):
        errors.append("Invalid x coordinates.")

    if not (0 <= ymin < ymax <= 1000):
        errors.append("Invalid y coordinates.")

    if errors:
        return errors

    # Rule 5: Validate the bounding box area.
    area_ratio = box_area_ratio(box)

    if not (BOX_AREA_MIN < area_ratio < BOX_AREA_MAX):
        errors.append("Box area ratio is outside the allowed range.")

    return errors



def prediction_errors(pred: dict) -> list[str]:
    """Kiểm tra schema + nhất quán abstain/box của 1 dòng prediction (rỗng = hợp lệ).

    Quy tắc 1: abstain == True  -> decision == "ABSTAIN", abstain_reason ∈ ABSTAIN_REASONS,
                                   box_norm1000 là None hoặc [].
    Quy tắc 2: abstain == False -> decision ∈ {APPROVE, REJECT}, abstain_reason là None,
                                   box_norm1000 hợp lệ theo box_errors().
    Cũng yêu cầu: image_id (str), category (str), latency_ms > 0, model_name (str).
    """
    # TODO(student): implement theo docstring ở trên.
    if not isinstance(pred, dict):
        return ["Prediction must be a dictionary."]

    errors = []

    for field in ("image_id", "category", "model_name"):
        value = pred.get(field)
        if not isinstance(value, str) or not value.strip():
            errors.append(f"Invalid {field}.")

    latency = pred.get("latency_ms")

    if (isinstance(latency, bool)
            or not isinstance(latency, (int, float))
            or not math.isfinite(latency)
            or latency <= 0):
        errors.append("Invalid latency_ms.")

    for field in ("decision", "abstain", "abstain_reason", "box_norm1000"):
        if field not in pred:
            errors.append(f"Missing {field}.")

    abstain = pred.get("abstain")
    decision = pred.get("decision")
    reason = pred.get("abstain_reason")
    box = pred.get("box_norm1000")

    if type(abstain) is not bool:
        errors.append("abstain must be a boolean.")

    elif abstain:
        if decision != "ABSTAIN":
            errors.append("Abstention requires ABSTAIN decision.")

        if reason not in ABSTAIN_REASONS:
            errors.append("Invalid abstain_reason.")

        if box is not None and box != []:
            errors.append("Abstention must not contain a box.")

    else:
        if decision not in DECISIONS or decision == "ABSTAIN":
            errors.append("Expected APPROVE or REJECT.")

        if reason is not None:
            errors.append("abstain_reason must be None.")

        errors.extend(box_errors(box))

    return errors


def wilson_ci(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson score cho tỉ lệ k/n. n == 0 -> (0.0, 1.0)."""
    # TODO(student): implement theo docstring ở trên.
    if n == 0:
        return (0.0, 1.0)

    if n < 0 or not 0 <= k <= n:
        raise ValueError("Expected 0 <= k <= n.")

    p = k / n
    z2 = z * z
    denominator = 1 + z2 / n

    center = (p + z2 / (2 * n)) / denominator

    margin = z * math.sqrt(
        p * (1 - p) / n + z2 / (4 * n * n)
    ) / denominator

    return (
        max(0.0, center - margin),
        min(1.0, center + margin)
    )
