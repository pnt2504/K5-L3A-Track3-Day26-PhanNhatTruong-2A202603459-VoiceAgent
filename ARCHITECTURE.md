# Voice Agent Architecture Record

## 1. System overview

Agent hỗ trợ học viên hỏi về yêu cầu, cấu hình và cách nộp bài lab Day 26. Nguồn kiến thức là README.md, CHECKPOINTS.md, SUBMISSION.md, RUBRIC.md và docs/02-tuning.md của repo. Tài liệu không đại diện cho quy định chung của trường.

```text
Micro → SmallWebRTC → VAD → STT → LLM ↔ search_knowledge → knowledge/faq.md
Loa   ← SmallWebRTC ← TTS ← LLM
                                  ↘ logs/transcript-<session>.jsonl
```

## 2. Thành phần và cấu hình chốt

| Thành phần | Provider / model | Tham số chính | Lý do chọn |
| --- | --- | --- | --- |
| STT | Faster Whisper small | CPU, int8, tiếng Việt | Không cần API key; cần cải thiện lỗi nhận dạng |
| LLM | Gateway tương thích OpenAI / cx/gpt-6-sol | temperature 0.3; tối đa 300 token | Đã thử gọi tool thành công |
| TTS | Piper / vi_VN-vais1000-medium | CPU, giọng tiếng Việt | Chạy cục bộ, không cần API key |
| VAD / turn-taking | Silero | stop 0.6 giây, confidence 0.7, cho phép ngắt lời | Cấu hình hiện dùng; chưa so sánh đủ để kết luận tối ưu |
| Knowledge base | knowledge/faq.md, 20 mục | KB_TOP_K=3, KB_MIN_SCORE=0.2 | Nguồn là tài liệu bài lab trong repo |

Các tham số trên là cấu hình cục bộ hiện dùng. Cài thêm `.[local-speech]`; model tải vào `models/` và không commit. VieNeu trên máy chưa dùng được trong môi trường Python hiện có.

## 3. Grounding và an toàn

System prompt yêu cầu gọi `search_knowledge` cho câu hỏi kiến thức, chỉ dùng kết quả tool và từ chối nếu `found=false`; câu mơ hồ thì hỏi lại. Retrieval dùng từ khóa, bỏ dấu và tính điểm IDF, nên không đảm bảo hiểu ngữ nghĩa: câu ngoài phạm vi có thể trùng từ và bị nhận nhầm. Bộ offline hiện có một ví dụ như vậy trong EVALUATION.md. Prompt là hướng dẫn cho LLM, không phải bảo đảm tuyệt đối; phải kiểm tra câu trả lời thực tế.

Không commit `.env`, API key, file ghi âm hay log phiên. Transcript có thể chứa nội dung người dùng nói; chỉ trích nội dung cần thiết vào báo cáo và loại bỏ thông tin nhạy cảm.

## 4. Thí nghiệm tuning

Đo latency từ lúc người nói kết thúc câu đến khi nghe âm thanh đầu tiên của bot. Thử mỗi cấu hình với cùng ít nhất 5 câu; khởi động lại agent sau mỗi lần sửa `.env`.

Các giá trị trong bảng là kết quả đo do người thực hiện cung cấp, mỗi cấu hình thử 5 lượt.

| # | Thay đổi so với baseline | Latency TB (s) | Số lần bị cắt lời | Đúng / tổng | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| 0 | Baseline OpenAI (`.env.example`) | 2,3 | 0/5 | 4/5 | Số đo do người thực hiện cung cấp. |
| 1 | Whisper/Piper cục bộ; VAD_STOP_SECS=0.2 | 2,1 | 2/5 | 3/5 | Phản hồi nhanh nhưng dễ kết thúc lượt quá sớm khi người dùng ngập ngừng. |
| 2 | Whisper/Piper cục bộ; VAD_STOP_SECS=0.6 | 2,5 | 0/5 | 4/5 | Tốc độ tương đối tốt, nhận dạng ổn định hơn, ít bị cắt câu. |
| 3 | Whisper/Piper cục bộ; VAD_STOP_SECS=1.0 | 2,9 | 0/5 | 4/5 | Ít cắt lời nhưng chờ lâu hơn trước khi bắt đầu trả lời. |

Kết luận cấu hình chốt và trade-off: chọn cấu hình cục bộ với `VAD_STOP_SECS=0.6`. Trong 5 lượt thử, latency trung bình là 2,5 giây, bot không cắt lời và trả lời đúng 4/5 câu. So với cấu hình cục bộ 1.0, thời gian phản hồi trung bình ngắn hơn 0,4 giây với cùng số lần cắt lời và số câu đúng. Baseline OpenAI đạt 2,3 giây và cùng kết quả 0/5 lần cắt lời, 4/5 câu đúng; cấu hình cục bộ được chọn để không cần API trả phí cho STT/TTS.

## 5. Failure policy

| Tình huống | Hành vi mong muốn | Đã kiểm tra? |
| --- | --- | --- |
| Câu ngoài tài liệu | Từ chối lịch sự khi tool không tìm thấy | Đã từ chối câu thời tiết trong video; offline có trường hợp false positive |
| STT nghe sai hoặc câu mơ hồ | Hỏi lại | Video có trường hợp bot hỏi lại sau khi STT nhận sai |
| Người dùng ngắt lời | Dừng bot và nhận lượt mới khi bật interruptions | Chưa kiểm thử bằng giọng |
| Provider 401, 429 hoặc timeout | Báo lỗi/kiểm tra key, quota và kết nối; không giả vờ đã trả lời | Chưa kiểm thử online |
| Người dùng im lặng | Chờ người dùng nói | Chưa kiểm thử bằng giọng |

## 6. Reproducibility

Môi trường đã cài: Python 3.12.13 và pipecat-ai 1.18.0 trên Windows. Tạo `.env` từ `.env.example`, điền key riêng, kích hoạt `.venv`, chạy `voice-agent check --online`, `voice-agent run`, mở `http://localhost:7860/client`. Cần tự ghi thiết bị và điều kiện mạng khi đo. Lệnh `voice-agent eval` chỉ kiểm tra retrieval offline, không thay thế kiểm thử giọng nói.

Kiểm tra gateway do người dùng cung cấp: model `cx/gpt-6-sol` trả lời được và trả về tool call trong thử nghiệm riêng. `LLM_BASE_URL` chỉ áp dụng cho LLM; dùng Whisper/Piper cục bộ để không cần khóa OpenAI cho STT/TTS. Đã nạp được hai model và thử Whisper nhận dạng audio tổng hợp của Piper; kết quả có lỗi từ. Kết quả tuning ba cấu hình được người thực hiện cung cấp ở mục 4. Không ghi endpoint riêng hoặc khóa vào repo.
