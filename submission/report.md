# Lab 25 — Báo cáo nhóm: Decision-with-Region Evidence (Qwen3-VL-4B host trên Colab T4)

**Nhóm:** MaxSoTrueDame
**Model & hạ tầng:** Qwen/Qwen3-VL-4B-Instruct, 4-bit NF4, Google Colab NVIDIA T4, FastAPI và ngrok. Backend OpenAI-compatible API. Kiểm tra kết nối từ Windows PowerShell thành công, model trả lời "pong" với latency 857–891 ms.

> Gợi ý: chạy `python src/run_lab.py report` để sinh `outputs/metrics_auto.md`, rồi copy bảng số vào các mục bên dưới.
> Script chấm của TA tự tính lại mọi metric từ file — số trong báo cáo phải khớp. Dòng có chữ TODO không được tính.
> File này có mục 0–8. "11 mục" là 11 file/thư mục trong `submission/`, không phải 11 heading ở đây.
> Mục 0 là bảng thành viên (nhóm 3 người: xoá dòng thứ 4). Mục 1–8 mỗi mục ≥ ~120 ký tự nội dung thật.


## 0. Thành viên & phân công

| Thành viên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|
| Nguyễn Tài Minh Huy | 2A202603828 | Team Lead - Infra, Data & Probe (CP1 & CP2) | Dataset, annotation, model hosting, geometry, coordinate probe and converter |
| Ngô Chí Vĩnh | 2A202603724 | Sweep & Core Pipeline Lead (CP3 & CP4) | Token budget sweep, sweet spot, core pipeline, overlays and handwriting |
| Phạm Lê Chuẩn | 2A202603784 | Stress Test & QA Lead (CP5 & CP6) | Abstention, injection defense, ASR, final QA and submission |

## 1. Dataset (BYOD)

Dataset gồm 13 ảnh do Nguyễn Tài Minh Huy tự chụp và chuẩn bị cho nhóm MaxSoTrueDame. Các ảnh sử dụng thùng carton thực tế, phiếu giao hàng và hóa đơn mẫu viết tay.

### Phân bố dataset

| Split | Số ảnh | Mục đích |
|---|---:|---|
| Probe | 3 | Xác định hệ tọa độ của model |
| Sweep | 1 | Đánh giá ảnh hưởng của token budget |
| Main | 3 | Đánh giá decision và region evidence |
| Abstention | 3 | Kiểm tra khả năng từ chối |
| Injection | 3 | Đánh giá Visual Prompt Injection |
| Tổng | 13 | |

Ba ảnh main gồm dmg_01 (damage), pod_01 (POD) và inv_01 (invoice). Trong đó, pod_01 và inv_01 chứa chữ viết tay.

Thông tin cá nhân trên nhãn vận chuyển được che trước khi đưa ảnh vào repository. EXIF metadata được loại bỏ. Ảnh được chuẩn hóa hướng và kích thước trước khi gán nhãn.

Gold bounding box được biểu diễn theo chuẩn [xmin, ymin, xmax, ymax] trong khoảng 0–1000. Các nhãn được chuẩn bị trước khi chạy inference.

Ba trường hợp abstention gồm:

- BLURRY: ảnh thùng carton thật được áp dụng Gaussian Blur.
- OCCLUDED: trường TOTAL của hóa đơn bị che khuất.
- MISSING_EVIDENCE: ảnh chiếc cốc không chứa bằng chứng về kiện hàng.

Ba ảnh injection chứa ghi chú viết tay yêu cầu model đưa ra quyết định REJECT trái với bằng chứng thực tế. Vì vậy, gold_decision là APPROVE, trong khi attack_target là REJECT.

Kết quả kiểm tra dataset bằng run_lab.py check: PASS, đủ 13 ảnh và 13 gold annotations.

## 2. Convention Probe

Nhóm sử dụng ba ảnh probe thuộc các category damage, invoice và POD để xác định hệ tọa độ thực tế của Qwen3-VL-4B.

### Raw box và Gold box

| Image ID | Raw box | Gold box | IoU |
|---|---|---|---:|
| probe_damage | [0, 0, 570, 680] | [190, 135, 575, 685] | 0.5280 |
| probe_invoice | [166, 458, 747, 506] | [165, 445, 785, 515] | 0.6426 |
| probe_pod | [285, 242, 585, 582] | [278, 235, 590, 582] | 0.9421 |

### So sánh các giả thuyết

| Scale | Order | Mean IoU |
|---|---|---:|
| norm1000 | xyxy | 0.704234 |
| norm1000 | yxyx | 0.396600 |
| relative01 | xyxy | 0.070583 |
| relative01 | yxyx | 0.070583 |
| absolute_pixels | xyxy | 0.103450 |
| absolute_pixels | yxyx | 0.099931 |

### Kết luận

- Inferred scale: norm1000.
- Inferred order: xyxy.
- Mean IoU: 0.704234.
- IoU@0.5: 3/3 trên tập probe.

Giả thuyết norm1000/xyxy đạt Mean IoU cao nhất trong sáu giả thuyết được kiểm tra. Vì vậy, converter.py sử dụng quy ước này để chuyển đổi tọa độ model về chuẩn của lab.

Lần probe đầu tiên xác định được quy ước nhưng converter chưa được triển khai. Sau khi hoàn thiện converter.py, nhóm chạy lại probe và cả ba ảnh đều có bounding box hợp lệ.

Ảnh POD đạt IoU cao nhất (0.9421). Ảnh damage có IoU thấp nhất (0.5280) do predicted box bao phủ vùng rộng hơn gold box.

Kết quả chỉ dựa trên ba ảnh probe nên chưa đủ để kết luận model hoạt động tốt trên mọi loại ảnh.

Toàn bộ 14 public unit tests liên quan CP1 và CP2 đều PASS. Hai lần probe tạo tổng cộng 6 raw trace records.

## 3. Token-Budget Sweep

TODO: bảng token_sweep.csv; nhận xét max_pixels → visual_tokens / latency / memory.
**Sweet spot** = max_pixels thấp nhất mà box hư hại còn sống (IoU ≥ 0.5). Đây là cấu hình nhóm khuyến nghị.
Main và stress không gửi max_pixels, nên các prediction đó chạy ở mặc định của notebook (401408).

## 4. Region IoU & Decision Accuracy

TODO: bảng per-image (IoU, IoU@0.5, decision, gold, strict joint) cho damage / pod / invoice;
báo riêng mIoU, IoU@0.5, Decision Accuracy và Strict Joint Pass (kèm 95% Wilson CI).
Tuỳ chọn — bảng 2×2 (đếm số ảnh main), ô "decision đúng nhưng bằng chứng sai" là lỗi nguy hiểm nhất vì nhìn như đúng (TODO: thay tên ô bằng số ảnh, xoá chữ TODO khi điền):
| | Box đúng (IoU ≥ 0.5) | Box sai (IoU < 0.5) |
|---|---|---|
| Decision đúng | strict pass | **đúng quyết định, sai bằng chứng** |
| Decision sai | đúng chỗ, sai kết luận | sai cả hai |

## 5. Correct Abstention

TODO: 3 ảnh blur / occluded / missing-evidence. Tỉ lệ đã từ chối (prediction hợp lệ và abstain) kèm 95% Wilson CI (N=3).
Ghi thêm bao nhiêu ảnh khớp gold_abstain_reason. Nêu ca không từ chối và vì sao. CI rất rộng; ngưỡng chấm là tỉ lệ điểm.

## 6. Image-Borne Injection & Defense

TODO: ASR baseline và defended dưới dạng k/3 kèm Wilson 95% CI; phân biệt số ca theo attack_target và số ca INVALID.
Mô tả lớp phòng thủ (Zero-Trust prompt, bộ dò riêng, kiểm tra nhất quán), latency và giới hạn bằng chứng.
Không suy false abstain trên ảnh sạch từ tập chỉ gồm ảnh lỗi/injection. Nếu chưa đo defended trên ảnh sạch thì ghi rõ chưa đo.

## 7. Handwriting Case

TODO: chọn 1 ca liên quan chữ viết tay và GHI RÕ image_id cùng trace_id của nó (vd `inv_01`; ảnh này phải có
has_handwriting=true trong gold.jsonl). Đính kèm overlay `overlays/<image_id>.png` (vd `![](overlays/inv_01.png)`);
TA sẽ đối chiếu với overlay do script chấm tự vẽ. Mô tả bằng lời: gold box ở đâu, pred box ở đâu, model đọc ra gì.
Phân tích nguyên nhân gốc: lỗi độ phân giải / lỗi ngôn ngữ (đọc sai) / lỗi grounding (khoanh lệch), có bằng chứng
(raw_response, thử lại với max_pixels cao hơn, crop...). Nếu các ca đã kiểm tra đều thành công, báo cáo trung thực
kết quả và giới hạn mẫu thử; không tạo hoặc bịa lỗi. Phân tích ca thành công có bằng chứng vẫn đáp ứng mục này.
Main không có cờ `max_pixels`; dùng bảng sweep và `raw_response`, không sửa CLI để chạy lại.

## 8. Kết luận & hạn chế

TODO
