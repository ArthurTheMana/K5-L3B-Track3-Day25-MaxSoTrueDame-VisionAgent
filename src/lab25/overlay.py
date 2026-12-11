"""Bước 6 — Visual overlay: Gold box (xanh lá) + Predicted box (đỏ)."""
from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageOps

GOLD_COLOR = (0, 200, 0)
PRED_COLOR = (230, 0, 0)


def norm1000_to_pixels(box, img_w: int, img_h: int) -> list[int]:
    """[xmin, ymin, xmax, ymax] 0–1000 -> pixel của ảnh kích thước (img_w, img_h)."""
    xmin, ymin, xmax, ymax = (float(v) for v in box)

    def scale(v: float, size: int) -> int:
        return int(round(min(max(v, 0.0), 1000.0) / 1000.0 * size))

    return [scale(xmin, img_w), scale(ymin, img_h), scale(xmax, img_w), scale(ymax, img_h)]


def _load_font(size: int):
    try:
        return ImageFont.load_default(size=size)  # Pillow >= 10.1
    except TypeError:
        return ImageFont.load_default()


def _draw_label(draw: ImageDraw.ImageDraw, xy, text: str, font, fg, bg) -> None:
    """Draw `text` on a solid `bg` rectangle with its top-left corner at `xy`."""
    left, top, right, bottom = draw.textbbox(xy, text, font=font)
    pad = 3
    draw.rectangle([left - pad, top - pad, right + pad, bottom + pad], fill=bg)
    draw.text(xy, text, fill=fg, font=font)


def draw_overlay(image_path, gold_box, pred_box, out_path, caption: str = "") -> Path:
    """Vẽ gold (xanh lá) và pred (đỏ) lên ảnh gốc, lưu PNG vào out_path.

    - gold_box / pred_box: box 0–1000 hoặc None (bỏ qua box None).
    - Độ dày nét tỉ lệ với kích thước ảnh (≥ 3 px), có nhãn "GOLD"/"PRED".
    - caption (tuỳ chọn) in ở góc trên trái trên nền đen.
    """
    with Image.open(image_path) as src:
        im = ImageOps.exif_transpose(src).convert("RGB")
    w, h = im.size
    draw = ImageDraw.Draw(im)
    width = max(3, round(min(w, h) / 200))
    font = _load_font(max(12, round(min(w, h) / 40)))

    text_h = draw.textbbox((0, 0), "GOLD", font=font)[3]
    pad = 3
    top_limit = text_h + 2 * pad + 8 if caption else 0  # keep labels clear of the caption band

    boxes = [(norm1000_to_pixels(box, w, h), color, label)
             for box, color, label in ((gold_box, GOLD_COLOR, "GOLD"), (pred_box, PRED_COLOR, "PRED"))
             if box is not None and len(box) == 4]
    for (x1, y1, x2, y2), color, _ in boxes:
        draw.rectangle([x1, y1, x2, y2], outline=color, width=width)

    # Labels go on after every outline so no rectangle can paint over them.
    for (x1, y1, x2, y2), color, label in boxes:
        # GOLD label above the box, PRED label below it, so the two never collide;
        # fall back to inside the box when the outside spot is off-image or under the caption.
        if label == "GOLD":
            ty = y1 - text_h - pad - width
            if ty < top_limit:
                ty = max(y1 + width + pad, top_limit)
        else:
            ty = y2 + width + pad
            if ty + text_h + pad > h:
                ty = y2 - width - pad - text_h
            ty = max(ty, top_limit)
        _draw_label(draw, (x1 + width + pad, ty), label, font, fg=(255, 255, 255), bg=color)

    if caption:
        _draw_label(draw, (6, 6), caption, font, fg=(255, 255, 255), bg=(0, 0, 0))

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    im.save(out_path, format="PNG")
    return out_path
