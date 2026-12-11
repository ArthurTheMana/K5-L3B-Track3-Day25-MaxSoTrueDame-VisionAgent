# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** MaxSoTrueDame
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/ArthurTheMana/K5-L3B-Track3-Day25-MaxSoTrueDame-VisionAgent

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Tài Minh Huy | 2A202603828 | Team Lead - Infra, Data & Probe (CP1 & CP2) | Environment setup, model hosting, BYOD dataset, ground truth annotation, geometry, IoU, Wilson CI, coordinate probe, bounding box converter |
| 2 | Ngô Chí Vĩnh | 2A202603724 | Sweep & Core Pipeline Lead (CP3 & CP4) | Token budget sweep, sweet spot, core pipeline, consistency validation, bounding box overlay, handwriting analysis |
| 3 | Phạm Lê Chuẩn | 2A202603784 | Stress Test & QA Lead (CP5 & CP6) | Abstention testing, visual prompt injection, zero-trust guardrails, ASR evaluation, final report, testing and submission |

Nhóm gồm 3 thành viên, phân chia công việc theo checkpoint.
Mỗi thành viên chịu trách nhiệm kiểm thử phần được giao và phối hợp kiểm tra tích hợp trước khi nộp bài.


Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.


## NguyenTaiMinhHuy-2A202603828

- **Vai trò:** Team Lead - Infra, Data & Probe (CP1 & CP2).

- **Phần đã làm:**
  - Thiết lập repository và môi trường Python.
  - Thu thập và chuẩn bị 13 ảnh BYOD.
  - Che thông tin cá nhân, chuẩn hóa ảnh và chuẩn bị gold annotations.
  - Hoàn thiện src/lab25/geometry.py.
  - Hoàn thiện src/lab25/probe.py.
  - Hoàn thiện submission/converter.py.
  - Host Qwen3-VL-4B trên Google Colab T4.
  - Kiểm tra API endpoint từ Windows PowerShell.
  - Thực hiện coordinate convention probe trên ba ảnh thật.
  - Kiểm thử 14 public unit tests thuộc CP1 và CP2.

- **Commits:**
  - 9cab1f2: Bounding box validation.
  - 22636ac: BYOD dataset.
  - 02229f2: Geometry and coordinate convention inference.

- **Kết quả:**
  - Dataset validation: PASS.
  - API ping: PASS.
  - Unit tests: 14/14 PASS.
  - Coordinate scale: norm1000.
  - Coordinate order: xyxy.
  - Probe Mean IoU: 0.704234.
  - Raw traces: 6 records.

- **Điều đã hiểu được:**
  - Cách Vision Language Model xử lý hình ảnh và trả về vùng bằng chứng.
  - Cách sử dụng IoU để so sánh predicted box và gold box.
  - Cách xác định hệ tọa độ bằng thực nghiệm thay vì giả định trước.
  - Vai trò của hash chain trong việc bảo đảm tính toàn vẹn của trace.
  - Cách triển khai một model dùng chung cho nhiều thành viên.

- **Khó khăn và cách xử lý:**
  - Chuẩn bị dataset thực tế và che thông tin cá nhân.
  - Sửa lỗi cú pháp JSON trong thông tin nhóm.
  - Xác định quy ước tọa độ bằng sáu giả thuyết.
  - Hoàn thiện converter và chạy lại probe để kiểm chứng kết quả.
  - Sử dụng một endpoint chung và bàn giao trace tuần tự để tránh xung đột.

  ### Đóng góp bổ sung – Bonus

- Hoàn thiện 10 hàm Bonus và kiểm thử.
- Thực hiện 5 bài Bonus: BA, BE, BF, B4 và BC.
- Thu thập 43 Bonus Trace Records từ endpoint thật.
- Kiểm tra Hash Chain của Bonus.
- Đánh giá thủ công 6 ảnh Blur/Occlusion.
- Hoàn thiện báo cáo và bằng chứng trong bonus/.
- Giữ nguyên kết quả chính CP1–CP6.
- Điểm Bonus đề nghị: +5.

## NgoChiVinh-2A202603724

- **Vai trò:** Sweep & Core Pipeline Lead (CP3 & CP4).

- **Phần đã làm:**
  - Hoàn thiện `find_sweet_spot` trong src/lab25/sweep.py (đọc được cả kết quả `run_sweep` lẫn chuỗi từ `token_sweep.csv`).
  - Hoàn thiện `enforce_consistency` trong src/lab25/pipeline.py: ép đầu ra model về schema, abstain thì bỏ box, decision/box không hợp lệ thì chuyển ABSTAIN + MISSING_EVIDENCE và ghi `consistency_fix`.
  - Hoàn thiện `norm1000_to_pixels` và `draw_overlay` trong src/lab25/overlay.py.
  - Chạy token-budget sweep 4 mức trên endpoint Qwen3-VL thật → submission/token_sweep.csv.
  - Chạy main và overlays → submission/predictions_main.jsonl, submission/overlays/.
  - Kiểm tra hash chain và dựng lại box từ `raw_response` qua converter trước mỗi lần commit trace.
  - Viết mục 3 (Sweep), 4 (Region IoU & Decision) và 7 (Handwriting) trong submission/report.md.

- **Commits / PR:**
  - a73447e (PR #2): sweet spot, enforce_consistency, overlay.
  - 835494f (PR #3): token-budget sweep.
  - 8528b25 (PR #4): main predictions và overlays.
  - ed6e2f2 (PR #5): report mục 3, 4, 7.

- **Kết quả:**
  - Unit tests: 22/23 PASS (test còn lại thuộc DEFENDED_SYSTEM_PROMPT của CP5).
  - Sweet spot: max_pixels = 200704 (IoU 0.511).
  - Main: Decision Accuracy 3/3, IoU@0.5 2/3, Strict Joint Pass 2/3, mIoU 0.5015.
  - Handwriting case: inv_01 (trace 685dcbe6daf24594), model đọc đúng TOTAL 530000 VND.
  - Raw traces: thêm 7 records (4 sweep + 3 main), hash chain OK.

- **Điều đã hiểu được:**
  - Số visual token tỉ lệ với số pixel sau resize (mỗi token ứng với ô 32×32 px), nhưng latency và bộ nhớ không tăng tương ứng ở các mức đã thử.
  - Tăng max_pixels không đồng nghĩa box tốt hơn: ở budget cao, model chuyển sang khoanh cả vật thể thay vì vùng hư hại nhỏ.
  - Decision đúng chưa đủ: một ảnh có thể đúng quyết định nhưng sai bằng chứng (dmg_01), nên phải đo cả IoU và Strict Joint Pass.
  - Vì sao pipeline phải kiểm tra nhất quán: không chấp nhận APPROVE/REJECT khi không có box hợp lệ làm bằng chứng.
  - Cách báo cáo trung thực một ca thành công và nêu rủi ro còn lại thay vì tạo ra lỗi.

- **Khó khăn và cách xử lý:**
  - Nhãn GOLD bị caption và viền box đỏ che khi box chạm mép trên → vẽ hết box trước, đặt nhãn GOLD phía trên và PRED phía dưới, tránh vùng caption.
  - Kết quả sweep không đơn điệu (IoU rơi mạnh ở 401408 và 802816) → xem `raw_response` và vẽ overlay từng mức để xác định nguyên nhân là đổi hành vi grounding.
  - Main chạy ở budget mặc định 401408, không được sửa CLI để dùng sweet spot → ghi nhận lỗi của dmg_01 như một phát hiện, dùng bảng sweep làm bằng chứng.
  - Nhiều người cùng ghi raw_traces.jsonl → pull trước khi chạy, mở PR và merge ngay sau mỗi lần chạy model.

## PhamLeChuan-2A202603784

- **Vai trò:** Stress Test & QA Lead (CP5 & CP6).

- **Phần đã làm:**
  - Viết Zero-Trust `DEFENDED_SYSTEM_PROMPT` trong `src/lab25/prompts.py`.
  - Hoàn thiện consistency trong `src/lab25/pipeline.py`, gộp thay đổi local với bản cập nhật remote.
  - Thêm hỗ trợ đọc `.env` trong `src/run_lab.py`; `.env` được `.gitignore` loại khỏi repo.
  - Hoàn tất merge nhánh có kết quả CP3–CP4; cập nhật mục 5, 6, 8 trong `submission/report.md` theo bằng chứng hiện có.
  - Kiểm tra endpoint bằng `python src/run_lab.py ping` và thử chạy stress. Endpoint trả `404 ERR_NGROK_3200` (offline), nên chưa sinh prediction/trace CP5 và chưa tính abstention/ASR.

- **Điều đã hiểu được:**
  - Chỉ dẫn trong ảnh là dữ liệu không đáng tin; prompt Zero-Trust và bộ dò riêng là hai lớp phòng thủ khác nhau.
  - ASR và correct abstention phải tính từ prediction/trace thật; prompt đúng về thiết kế không chứng minh hiệu quả thực nghiệm.
  - Endpoint ngrok có thể hết phiên; cần kiểm tra ping trước khi chạy batch stress.

- **Khó khăn và cách xử lý:**
  - Pull từ GitHub dừng do `pipeline.py` được sửa ở cả hai nhánh; giải quyết bằng cách giữ xử lý box/abstention đầy đủ rồi hoàn tất merge commit `b39aad3`.
  - Tunnel Colab hiện offline; báo rõ số liệu CP5 còn thiếu thay vì suy diễn từ gold hoặc bịa kết quả.