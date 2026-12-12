# Hỏi đáp hướng dẫn lab Day 26

Nguồn: README.md, CHECKPOINTS.md, SUBMISSION.md, RUBRIC.md và docs/02-tuning.md trong repo này. Phạm vi chỉ là hướng dẫn của bài lab, không phải quy định chung của trường.

## Mục tiêu bài lab Day 26 là gì?
Xây dựng voice agent hỏi đáp tiếng Việt thời gian thực trên trình duyệt, trả lời dựa trên tài liệu và từ chối khi không có thông tin.

## Làm bài cá nhân hay theo nhóm?
Có thể làm cá nhân hoặc nhóm từ hai đến ba người. Nếu làm nhóm, điền đầy đủ thành viên trong TEAM.md và dùng chung một repo.

## Thời lượng và hạn nộp bài lab?
Thời lượng dự kiến là bốn giờ. Hạn nộp là 23 giờ 59 phút ngày làm lab theo giờ Việt Nam; coach có thể gia hạn tối đa 48 giờ.

## Cần chuẩn bị gì để chạy voice agent?
Cần Python từ 3.11 đến 3.14, trình duyệt Chrome hoặc Edge có micro và một OpenAI API key. Tạo môi trường ảo, cài dự án và điền key vào file .env.

## Chạy baseline và kết nối trình duyệt thế nào?
Chạy voice-agent run, mở localhost cổng 7860 đường dẫn client, bấm Connect và cho phép dùng micro. Hỏi thử năm câu và ghi lại vấn đề quan sát được.

## Knowledge base cần bao nhiêu mục?
Thay knowledge/faq.md bằng tài liệu thật của một chủ đề và viết ít nhất 15 mục hỏi đáp; mỗi mục có heading bắt đầu bằng hai dấu thăng.

## Đổi tên và lời chào của agent ở đâu?
Trong file .env, chỉnh AGENT_NAME, AGENT_PERSONA và AGENT_GREETING theo chủ đề đã chọn.

## Bộ câu hỏi đánh giá cần bao nhiêu câu?
Trong eval/questions.json viết ít nhất 15 câu, trong đó ít nhất ba câu ngoài phạm vi có expect là null. Câu hỏi nên diễn đạt khác heading, kể cả không dấu hoặc văn nói.

## Độ chính xác retrieval tối thiểu bao nhiêu?
Chạy voice-agent eval để đánh giá truy xuất tài liệu offline. Độ chính xác yêu cầu tối thiểu là 80 phần trăm.

## Tuning phải thử bao nhiêu cấu hình?
Thử ít nhất ba cấu hình; với mỗi cấu hình hỏi cùng ít nhất năm câu. Đo độ trễ và chất lượng, ghi kết quả cùng kết luận ở mục bốn của ARCHITECTURE.md.

## Độ trễ voice agent được đo thế nào?
Đo thời gian từ lúc người dùng ngừng nói đến khi nghe âm thanh đầu tiên của bot. Có thể bấm giờ; log terminal cũng in thời gian phản hồi đầu tiên của từng dịch vụ.

## VAD STOP SECS ảnh hưởng gì?
VAD_STOP_SECS quy định thời gian im lặng trước khi kiểm tra người dùng đã kết thúc lượt nói chưa. Giá trị thấp có thể phản hồi nhanh hơn nhưng dễ cắt ngang khi người nói ngập ngừng.

## Bật ngắt lời bot bằng cách nào?
Đặt ALLOW_INTERRUPTIONS=true trong .env để cho phép người dùng nói chen khi bot đang nói. Nên dùng tai nghe để tránh bot nghe tiếng loa của chính nó.

## Kiểm thử giọng nói end to end ra sao?
Hỏi bằng giọng nói toàn bộ câu trong eval/questions.json với cấu hình đã chọn. Dùng transcript trong logs để ghi câu STT nghe được và câu trả lời vào docs/EVALUATION.md.

## Video demo cần những tình huống nào?
Quay màn hình có tiếng dài một đến hai phút, gồm câu trả lời đúng tài liệu, một câu ngoài phạm vi bị từ chối và một lần người dùng ngắt lời bot.

## Đưa video demo lên đâu?
Tải video lên Google Drive, bật quyền bất kỳ ai có đường liên kết đều xem được, rồi dán link vào report/README.md. Không commit video hoặc file ghi âm vào repo.

## Mỗi cá nhân nộp link repo ở đâu?
Mỗi cá nhân tự nộp link repo lên LMS, kể cả khi làm nhóm. Các thành viên cùng nhóm nộp cùng một link repo.

## Kiểm tra bài trước khi nộp bằng lệnh nào?
Chạy ruff check, pytest và voice-agent submission-check. Ngoài ra kiểm tra CI xanh, tên repo đúng mẫu và link video mở được.

## Có được commit API key và transcript không?
Không commit file .env, API key hoặc file ghi âm. Chỉ đưa trích đoạn transcript vào EVALUATION.md; không đưa toàn bộ log phiên vào repo.

## Phần nâng cao có bắt buộc không?
Phần nâng cao là tùy chọn sau các checkpoint bắt buộc. Có thể được tối đa 10 điểm bonus nhưng tổng điểm cuối cùng không quá 100.
