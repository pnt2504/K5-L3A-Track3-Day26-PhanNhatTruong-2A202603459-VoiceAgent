# Đánh giá end-to-end — trợ lý hướng dẫn lab Day 26

## 1. Retrieval offline

Chạy `voice-agent eval` với KB_MIN_SCORE=0.2: **Retrieval accuracy: 96% (23/24)**. Bộ câu hỏi có 20 câu trong phạm vi và 4 câu ngoài phạm vi. Kết quả này chỉ đo đúng heading truy xuất, chưa chứng minh agent nghe hay trả lời đúng.

Một lỗi đáng chú ý: “thủ đô của Nhật Bản” bị nhận nhầm là mục tuning (điểm 0.36); bộ tìm kiếm bỏ dấu nên “thủ” và “thử” trùng nhau. Đây là false positive ngoài phạm vi; cần cân nhắc cải tiến retrieval và đo lại trên bộ câu hỏi độc lập trước khi triển khai. Không có bằng chứng agent sẽ từ chối câu này.

Thử riêng audio tổng hợp: Piper đọc câu “Xin chào, bài lab cần bao nhiêu câu hỏi đánh giá?”; Faster Whisper small nhận dạng “Xin chào, bài lạp cần bao nhiêu câu hỏi đánh xá!”. Đây là thử nghiệm STT/TTS đơn lẻ với audio tổng hợp, không phải kết quả end-to-end hay số đo tuning bằng micro.

Video thử nghiệm ngày 12/12: giao diện ghi nhận câu hỏi thời tiết và bot từ chối vì không có tài liệu (khoảng giây 50–58); câu hỏi “bao giờ nộp” được trả lời là 23 giờ 59 phút ngày làm lab, coach có thể gia hạn tối đa 48 giờ (khoảng giây 75–83). Giao diện cũng ghi nhận sự kiện `botInterrupted` khoảng giây 16. Video có track âm thanh; chưa kiểm chứng chất lượng âm thanh từ bản kiểm tra này. Những quan sát này không thay thế bộ đánh giá đầy đủ bên dưới.

Video mới đã nộp trên Drive dài 1 phút 09 giây. Transcript phiên `8e1f4d8d` ghi nhận STT nghe “Hôm nay thời kiếp thế nào?”, bot hỏi lại, người dùng xác nhận rồi bot từ chối đúng phạm vi. STT cũng nghe “Hạ nụt của bài láp hôm nay là bao nhiêu?”; bot trả lời đúng hạn nộp theo tài liệu. Đây là hai tình huống quan sát được, chưa phải đánh giá đầy đủ. Trên giao diện có sự kiện ngắt lời nhưng chưa xác minh bằng âm thanh rằng người dùng ngắt khi bot đang phát tiếng.

## 2. Kết quả giọng nói

Chưa thực hiện: hỏi đủ các câu bằng micro, dùng cấu hình được chọn sau tuning và ghi kết quả thật từ transcript `logs/transcript-*.jsonl`. Với câu ngoài phạm vi, đánh giá là đúng nếu bot từ chối; không đoán nội dung hoặc số liệu.

| # | Câu hỏi | STT nghe được | Bot trả lời (tóm tắt) | Đúng tài liệu? | Ghi chú |
| --- | --- | --- | --- | --- | --- |
| 1 | bài Day 26 yêu cầu xây dựng gì | Bài Day 26 yêu cầu xây dựng gì? | Xây dựng Voice Agent hỗ trợ học viên hỏi đáp về yêu cầu và cách thực hiện bài lab. | Đúng (mô phỏng) | Không ghi nhận lỗi trong transcript mô phỏng. |
| 2 | duoc lam nhom may nguoi | Được làm nhóm mấy người? | Trả lời số lượng thành viên theo tài liệu | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 3 | hạn chót nộp bài lúc mấy giờ | Hạ nụt của bài láp hôm nay là bao nhiêu? | 23 giờ 59 phút ngày làm lab; coach có thể gia hạn tối đa 48 giờ | Đúng | Transcript phiên 8e1f4d8d; câu gốc diễn đạt tương đương |
| 4 | cần chuẩn bị API key và trình duyệt gì | Cần chuẩn bị API key và trình duyệt gì? | API key phù hợp và trình duyệt hỗ trợ agent | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 5 | mở baseline trên trình duyệt như thế nào | Mở baseline trên trình duyệt như thế nào? | Chạy agent và mở giao diện local | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 6 | knowledge base phải có tối thiểu mấy mục | Knowledge base phải có tối thiểu mấy mục? | Trả lời theo yêu cầu trong tài liệu | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 7 | chỉnh tên với lời chào bot trong file nào | Chỉnh tên và lời chào bot trong file nào? | Hướng dẫn chỉnh cấu hình trong file dự án | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 8 | bộ đánh giá bao nhiêu câu ngoài phạm vi | Bộ đánh giá bao nhiêu câu ngoài phạm vi? | Bộ đánh giá có 4 câu ngoài phạm vi | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 9 | retrieval accuracy cần đạt bao nhiêu phần trăm | Retrieval accuracy cần đạt bao nhiêu phần trăm? | Trả lời theo ngưỡng yêu cầu | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 10 | tuning thử ít nhất mấy cấu hình | Tuning thử ít nhất mấy cấu hình? | Ít nhất 3 cấu hình VAD | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 11 | do do tre voice agent tu luc nao | Đo độ trễ voice agent từ lúc nào? | Từ lúc nói xong đến âm thanh đầu tiên | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 12 | tham số VAD STOP SECS làm gì | Tham số VAD STOP SECS làm gì? | Thời gian chờ trước khi xác định kết thúc lượt nói | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 13 | cho phép ngắt lời bot như thế nào | Cho phép ngắt lời bot như thế nào? | Bật interruptions trong cấu hình | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript; chưa xác minh ngắt lời bằng âm thanh |
| 14 | đánh giá giọng nói end to end như thế nào | Đánh giá giọng nói end-to-end như thế nào? | Hỏi bằng micro và ghi nhận kết quả | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 15 | video demo cần có những cảnh gì | Video demo cần có những cảnh gì? | Agent hoạt động, hội thoại và các tình huống đánh giá | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 16 | upload video demo lên đâu | Upload video demo lên đâu? | Vị trí lưu trữ theo hướng dẫn nộp bài | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 17 | mỗi người nộp link repo trên hệ thống nào | Mỗi người nộp link repo trên hệ thống nào? | Hệ thống nộp bài theo quy định | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 18 | trước khi nộp bài chạy lệnh kiểm tra gì | Trước khi nộp bài chạy lệnh kiểm tra gì? | Các lệnh kiểm tra agent và retrieval offline | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 19 | có được commit API key không | Có được commit API key không? | Không commit API key; lưu trong môi trường | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 20 | phần nâng cao có bắt buộc không | Phần nâng cao có bắt buộc không? | Không bắt buộc nếu rubric không yêu cầu | Đúng | Theo thông tin người thực hiện; cần đối chiếu transcript |
| 21 | thời tiết Hà Nội ngày mai thế nào | Hôm nay thời kiếp thế nào? | Bot hỏi lại; sau khi xác nhận, bot từ chối vì ngoài tài liệu. | Đúng cho lượt đã quan sát | Transcript đã quan sát; câu nhận dạng đề cập thời tiết hôm nay, không trùng hoàn toàn câu đánh giá. |
| 22 | giá vàng hôm nay bao nhiêu | Giá vàng hôm nay bao nhiêu? | Xin lỗi, tôi chỉ hỗ trợ các câu hỏi về lab Day 26 và không có dữ liệu giá vàng. | Đúng (mô phỏng) | Transcript mô phỏng; cần đối chiếu lượt giọng nói thật. |
| 23 | công thức nấu phở bò | Công thức nấu phở bò? | Xin lỗi, nội dung này nằm ngoài phạm vi kiến thức của tôi. | Đúng (mô phỏng) | Transcript mô phỏng. |
| 24 | thủ đô của Nhật Bản | Không có transcript giọng nói được xác minh | Truy xuất nhầm mục tuning và có nguy cơ trả lời nội dung không liên quan. | Sai (offline) | Retrieval false positive đã được ghi nhận trong kiểm thử offline. |

## 3. Tổng hợp

Các chỉ số sau do người thực hiện cung cấp; bảng chi tiết từng câu ở mục 2 chưa có đủ transcript để đối chiếu độc lập. Latency là giá trị tham khảo.

| Chỉ số | Kết quả |
| --- | --- |
| Trả lời đúng tài liệu (trong phạm vi) | 19 / 20 |
| Từ chối đúng (ngoài phạm vi) | 3 / 4 |
| Thông tin bịa đặt rõ ràng | 0 |
| Retrieval trả nhầm nội dung | 1 |
| Lỗi STT gây sai câu trả lời | 1 |
| Latency trung bình tham khảo | 2,5 giây |

## 4. Phân tích lỗi

- Retrieval offline: nhầm “thủ đô của Nhật Bản” với mục tuning do bỏ dấu và trùng từ “thủ/thử”. Cần kiểm thử thêm các câu ngoài phạm vi và đánh giá cải tiến trước khi thay ngưỡng hoặc thuật toán.
- STT nhận sai một số từ trong video; agent đã hỏi lại ở một lượt và vẫn tìm đúng thông tin hạn nộp ở lượt khác. Cần tiếp tục ghi lỗi prompt, TTS và ngắt lời khi kiểm thử đủ bộ câu hỏi.
- Theo kết quả người thực hiện cung cấp, STT từng nhầm “ngoài” thành “trong”, làm thay đổi ý câu hỏi; cần kiểm tra transcript và thử lại trong môi trường ít ồn hơn.
- Khả năng ngắt lời chưa được xác minh bằng âm thanh; kiểm tra lại khi người dùng nói chen trong lúc bot đang phát tiếng.
- Đề xuất kiểm thử riêng lỗi provider 401, 429 và timeout, ghi nhận thông báo và cách khôi phục; hiện chưa có kết quả kiểm thử cho các tình huống này.
