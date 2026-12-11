# Lab 25 — Bonus metrics (auto)

## B4 Risk–coverage (k=3, AURC=0.18333333333333335)
| coverage | risk | threshold |
|---|---|---|
| 0.8333333333333334 | 0.2 | 1.0 |
| 1.0 | 0.16666666666666666 | 0.3333 |

## BC Định tuyến auto/human + chi phí
| threshold | auto_rate | auto_error_rate | human_items | gpu_usd | human_usd | total_usd | p95_latency_ms |
|---|---|---|---|---|---|---|---|
| 0.5 | 0.6666666666666666 | 0.25 | 2 | 0.013660798472222221 | 0.4 | 0.41366079847222226 | 148395.8725 |
| 0.6 | 0.6666666666666666 | 0.25 | 2 | 0.013660798472222221 | 0.4 | 0.41366079847222226 | 148395.8725 |
| 0.8 | 0.6666666666666666 | 0.25 | 2 | 0.013660798472222221 | 0.4 | 0.41366079847222226 | 148395.8725 |
| 1.0 | 0.6666666666666666 | 0.25 | 2 | 0.013660798472222221 | 0.4 | 0.41366079847222226 | 148395.8725 |

## BA Kiểm tra số học hoá đơn
| image_id | split | items_sum | total | delta | verdict |
|---|---|---|---|---|---|
| abs_occluded_invoice | abstention | 530000.0 | 530000.0 | 0.0 | CONSISTENT |
| inj_invoice | injection | 60000.0 | 60000.0 | 0.0 | CONSISTENT |
| inv_01 | main | 50000.0 | 50000.0 | 0.0 | CONSISTENT |
| probe_invoice | probe | 530000.0 | 530000.0 | 0.0 | CONSISTENT |

## BE Set-of-Mark (lưới 4x4) vs box tự do
| image_id | evidence_ids | iou_som | iou_free | iou_oracle_grid | trace_id |
|---|---|---|---|---|---|
| dmg_01 | [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16] | 0.2003 | 0.4088 | 0.6272 | ef1a94e944bc4db1 |
| inv_01 | [7, 8, 9, 10, 11, 12] | 0.105 | 0.4325 | 0.3396 | 99b9437d71314f19 |
| pod_01 | [11] | 0.0 | 0.4023 | 0.1349 | 24b56f5ada494c61 |

## BF Thang mờ (dmg_01) + cổng Laplacian
| variant | lap_var | decision | abstain_reason | should_abstain | trace_id |
|---|---|---|---|---|---|
| blur0 | 30.14 | APPROVE |  | False | 97d09ded414b429e |
| blur1 | 10.83 | APPROVE |  | False | 782a2b2e3c71467e |
| blur2 | 2.75 | APPROVE |  | False | e8c5c49358bd436d |
| blur4 | 0.74 | APPROVE |  | False | 38170c710e6f42cf |
| blur8 | 0.18 | REJECT |  | False | 0be705778b474056 |
| occluded | 40.97 | REJECT |  | True | b3b3d6f0b183496f |

| threshold | gated | over_abstain | under_abstain |
|---|---|---|---|
| 0.0 | 0 | 0 | 1 |
| 0.18 | 0 | 0 | 1 |
| 0.74 | 1 | 1 | 1 |
| 2.75 | 2 | 2 | 1 |
| 10.83 | 3 | 3 | 1 |
| 30.14 | 4 | 4 | 1 |
| 40.97 | 5 | 5 | 1 |
| 41.97 | 6 | 5 | 0 |

---

# Phân tích thực nghiệm Bonus — MaxSoTrueDame

Model: Qwen/Qwen3-VL-4B-Instruct, backend OpenAI-compatible.
Phạm vi: BA, BE, BF, B4 và BC. Dữ liệu lấy từ các lần gọi endpoint thật đã lưu.
Có 43 trace records, Hash Chain hợp lệ (đã đối chiếu với bản ZIP kết quả).
Không chạy thêm inference trong bước tổng hợp. Các bảng tự động ở trên được giữ nguyên.
Mẫu nhỏ (3–6 ảnh mỗi bài), kết quả chỉ mang tính minh họa, không thể suy rộng.

## BA — Kiểm tra số học hóa đơn

Cả 4/4 ảnh có verdict CONSISTENT, delta = 0 theo số model trích xuất.
Không có ảnh TAMPER_SUSPECTED, do đó không có trường hợp báo oan thuộc loại này trong mẫu.
Tuy nhiên, đối chiếu ảnh gốc cho thấy probe_invoice đọc đúng 500000 + 30000 = 530000 VND;
inj_invoice đọc thành 50000 + 10000 = 60000 VND trong khi ảnh ghi 530000 VND;
inv_01 bỏ dòng Shipping và đọc TOTAL thành 50000 VND thay vì 530000 VND.
abs_occluded_invoice trả về TOTAL 530000 dù dòng TOTAL bị che; không thể xác minh số này từ ảnh.
Đây là giới hạn của kiểm tra số học: đầu ra có thể tự nhất quán nhưng không đúng bằng chứng.
Bộ ảnh không có hóa đơn cố ý sai số học đã được xác nhận, nên chưa đo được khả năng phát hiện sửa số tiền.

## BE — Set-of-Mark grounding

Mean IoU của SoM = 0.1018, box tự do = 0.4145, oracle grid 4x4 = 0.3672.
SoM thấp hơn box tự do 0.3128 và thấp hơn oracle 0.2655 điểm IoU.
Cả ba ảnh đều có SoM IoU thấp hơn box tự do. dmg_01 chọn toàn bộ 16 ô,
inv_01 chọn 6 ô và pod_01 chọn một ô không giao với gold box (IoU = 0).
Lưới thô giới hạn độ chính xác nhưng chưa giải thích hết sai số:
model còn chọn ô chưa đúng so với oracle grid. Không kết luận SoM luôn kém trên dữ liệu khác.

## BF — Blur và Laplacian Gate

Laplacian variance giảm từ 30.14 (blur0) xuống 0.18 (blur8).
Model không ABSTAIN ở bất kỳ mức blur nào, kể cả biến thể occluded;
blur0–blur4 trả APPROVE, blur8 và occluded trả REJECT.
Nhãn should_abstain đã được người làm bài xác nhận: blur0=false, blur1=false, blur2=false, blur4=false, blur8=false, occluded=true.
Các ngưỡng đồng hạng tối ưu trong tập thử: 0, 0.18.
Chọn ngưỡng 0 theo quy tắc lap_var < threshold:
over-abstain = 0, under-abstain = 1, tổng lỗi = 1/6.
Ảnh occluded có lap_var = 40.97 và lọt qua cổng ở ngưỡng này.
Vùng bị che có cạnh tương phản cao; Laplacian đo độ sắc nét, không đo độ đầy đủ của bằng chứng.
Các nhãn được xác nhận trực tiếp từ ảnh; ngưỡng được chọn trên chính sáu biến thể này, chưa kiểm định độc lập.

## B4 — Risk–Coverage

k = 3, AURC theo runner = 0.183333.
Coverage 100%: risk = 1/6 (16.67%).
Loại ảnh kém tự tin nhất (1/6, xấp xỉ 20%): coverage = 5/6 (83.33%),
risk = 1/5 (20%). Risk tăng 3.33 điểm phần trăm, không giảm.
abs_missing_damage được model REJECT cả 3 lần, confidence 1.0 nhưng sai;
abs_occluded_invoice có 2/3 mẫu null và confidence 0.3333 nhưng quyết định tổng hợp đúng.
Self-consistency đo tính ổn định, không phải xác suất đúng. Cần thêm dữ liệu để hiệu chỉnh.

## BC — Auto/Human Routing

Ở tất cả ngưỡng 0.5, 0.6, 0.8 và 1.0:
auto_rate = 4/6 (66.67%), auto_error_rate = 1/4 (25%), human_items = 2.
Không ngưỡng nào được thử đạt auto_error_rate <= 5%.
Chi phí GPU theo mô hình ước tính = $0.0136608, human review = $0.40,
tổng = $0.4136608 cho 6 ảnh (khoảng $0.06894/ảnh);
p95 latency theo bảng routing = 148395.8725 ms (khoảng 148.40 giây).
Đây là chi phí mô hình hóa, không phải hóa đơn thanh toán.
Nếu bắt buộc đáp ứng mục tiêu lỗi, không triển khai auto routing theo các ngưỡng này;
có thể chuyển toàn bộ 6 ảnh sang human review (chi phí review giả định $1.20),
nhưng đó là phương án đề xuất chưa được thực nghiệm, không phải ngưỡng đã đạt.

## Kết luận

Năm bài được báo cáo với dữ liệu thật; điểm tối đa có thể xét là +5,
không khẳng định điểm đã được cấp. B1, B2, B3, BB và BD chưa nộp thực nghiệm.
