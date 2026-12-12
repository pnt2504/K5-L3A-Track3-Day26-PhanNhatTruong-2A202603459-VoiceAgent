# Kiến trúc trợ lý hướng dẫn lab Day 26

## 1. Phạm vi và luồng xử lý

Agent hỗ trợ học viên hỏi về yêu cầu, cấu hình và cách nộp bài lab Day 26. Nguồn kiến thức là README.md, CHECKPOINTS.md, SUBMISSION.md, RUBRIC.md và docs/02-tuning.md của repo. Tài liệu không đại diện cho quy định chung của trường.

```text
Micro → SmallWebRTC → VAD → STT → LLM ↔ search_knowledge → knowledge/faq.md
Loa   ← SmallWebRTC ← TTS ← LLM
                                  ↘ logs/transcript-<session>.jsonl
```

## 2. Thành phần và cấu hình ban đầu

| Thành phần | Cấu hình trong .env.example | Lý do |
| --- | --- | --- |
| STT | OpenAI, gpt-4o-transcribe | Cấu hình baseline của starter |
| LLM | OpenAI, gpt-4.1-mini; temperature 0.3; tối đa 300 token | Baseline, temperature thấp để hạn chế sáng tác |
| TTS | OpenAI, gpt-realtime-2.1-mini, giọng marin, tốc độ 1.0 | Baseline; cần kiểm tra thực tế với key |
| VAD | Silero, stop 0.2 giây, confidence 0.7; cho phép ngắt lời | Baseline để thử nghiệm hội thoại |
| Knowledge | 20 mục từ tài liệu bài lab; top-k 3, ngưỡng 0.2 | Kiến thức có nguồn trong repo, dễ kiểm tra |

**Cấu hình cục bộ đang thử:** STT Faster Whisper `small` chạy CPU int8, LLM `cx/gpt-6-sol` qua gateway tương thích OpenAI, TTS Piper `vi_VN-vais1000-medium` chạy CPU. Cần cài `.[local-speech]`; các model cục bộ đặt ở `models/` và được Git bỏ qua. VieNeu có sẵn trong Python khác nhưng lần thử `turbo_gpu` thất bại vì PyTorch không tương thích, nên chưa sử dụng.

Đây là cấu hình ban đầu, chưa có cơ sở chọn là tốt nhất cho đến khi đo thực tế.

## 3. Grounding và bảo mật

System prompt yêu cầu gọi `search_knowledge` cho câu hỏi kiến thức, chỉ dùng kết quả tool và từ chối nếu `found=false`; câu mơ hồ thì hỏi lại. Retrieval dùng từ khóa, bỏ dấu và tính điểm IDF, nên không đảm bảo hiểu ngữ nghĩa: câu ngoài phạm vi có thể trùng từ và bị nhận nhầm. Bộ offline hiện có một ví dụ như vậy trong EVALUATION.md. Prompt là hướng dẫn cho LLM, không phải bảo đảm tuyệt đối; phải kiểm tra câu trả lời thực tế.

Không commit `.env`, API key, file ghi âm hay log phiên. Transcript có thể chứa nội dung người dùng nói; chỉ trích nội dung cần thiết vào báo cáo và loại bỏ thông tin nhạy cảm.

## 4. Thí nghiệm tuning

Chưa đo: cần chạy từng cấu hình với cùng ít nhất 5 câu, đo từ lúc ngừng nói đến âm thanh đầu tiên. Đo thực tế bằng đồng hồ hoặc bản ghi; TTFB từng service trong log không tự nó là latency end-to-end. Khởi động lại agent sau mỗi lần sửa `.env`.

| Cấu hình | Thay đổi so với baseline | Latency TB (s) | Số lần bot cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| A | VAD_STOP_SECS=0.2 | Chưa đo | Chưa đo | Chưa đo | Baseline |
| B | VAD_STOP_SECS=0.6 | Chưa đo | Chưa đo | Chưa đo | Kiểm tra ảnh hưởng khi ngập ngừng |
| C | VAD_STOP_SECS=1.0 | Chưa đo | Chưa đo | Chưa đo | Kiểm tra đánh đổi thời gian chờ |

Kết luận lựa chọn: chưa thể kết luận trước khi có số đo. Cần điền kết quả thật, mô tả điều kiện mạng và thiết bị, sau đó chọn cấu hình theo chất lượng và độ trễ.

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Trạng thái |
| --- | --- | --- |
| Câu ngoài tài liệu | Từ chối lịch sự khi tool không tìm thấy | Offline có trường hợp false positive; chưa kiểm thử bằng giọng |
| STT nghe sai hoặc câu mơ hồ | Hỏi lại | Chưa kiểm thử bằng giọng |
| Người dùng ngắt lời | Dừng bot và nhận lượt mới khi bật interruptions | Chưa kiểm thử bằng giọng |
| Provider 401, 429 hoặc timeout | Báo lỗi/kiểm tra key, quota và kết nối; không giả vờ đã trả lời | Chưa kiểm thử online |
| Người dùng im lặng | Chờ người dùng nói | Chưa kiểm thử bằng giọng |

## 6. Tái lập

Môi trường đã cài: Python 3.12.13 và pipecat-ai 1.18.0 trên Windows. Tạo `.env` từ `.env.example`, điền key riêng, kích hoạt `.venv`, chạy `voice-agent check --online`, `voice-agent run`, mở `http://localhost:7860/client`. Cần tự ghi thiết bị và điều kiện mạng khi đo. Lệnh `voice-agent eval` chỉ kiểm tra retrieval offline, không thay thế kiểm thử giọng nói.

Kiểm tra gateway do người dùng cung cấp: model `cx/gpt-6-sol` trả lời được và trả về tool call trong thử nghiệm riêng. `LLM_BASE_URL` chỉ áp dụng cho LLM; dùng Whisper/Piper cục bộ để không cần khóa OpenAI cho STT/TTS. Đã nạp được hai model và thử Whisper nhận dạng audio tổng hợp của Piper; kết quả có lỗi từ. Chưa kiểm thử end-to-end với micro hay đo tuning. Không ghi endpoint riêng hoặc khóa vào repo.
