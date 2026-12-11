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


## NguyenTaiMinhHuy-MSSV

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

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
