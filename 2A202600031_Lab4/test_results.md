# KẾT QUẢ TEST CASES

Test 1 — Direct Answer (Không cần tool)
```
Bạn: Xin chào! Tôi đang muốn đi du lịch nhưng chưa biết đi đâu.

TravelBuddy đang suy nghĩ...
Trả lời trực tiếp

TravelBuddy: Xin chào! Bạn có ý tưởng về nơi mình muốn đi hay không? Có thể là những điểm du lịch nổi tiếng ở Việt Nam như Đà Nẵng, Phú Quốc, Nha Trang hay Hà Nội, Hồ Chí Minh. Hơn nữa, bạn có ngân sách dự kiến cho chuyến đi này không? Số đêm lưu trú ra sao? Điều đó sẽ giúp mình tìm kiếm những lựa chọn phù hợp hơn!
```

Test 2 — Single Tool Call
```
Bạn: Tìm giúp tôi chuyến bay từ Hà Nội đi Đà Nẵng

TravelBuddy đang suy nghĩ...
Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Đà Nẵng'})
Trả lời trực tiếp

TravelBuddy: Dưới đây là danh sách các chuyến bay từ Hà Nội đi Đà Nẵng mà bạn có thể tham khảo:

1. Vietnam Airlines (economy): 06:00 -> 07:20, Giá vé: 1.450.000đ
2. Vietnam Airlines (business): 14:00 -> 15:20, Giá vé: 2.800.000đ
3. VietJet Air (economy): 08:30 -> 09:50, Giá vé: 890.000đ
4. Bamboo Airways (economy): 11:00 -> 12:20, Giá vé: 1.200.000đ

Nếu bạn cần thêm thông tin hoặc muốn đặt vé, hãy cho mình biết nhé!
```

Test 3 — Multi-Step Tool Chaining
```
Bạn: Tôi ở Hà Nội, muốn đi Phú Quốc 2 đêm, budget 5 triệu. Tư vấn giúp!

TravelBuddy đang suy nghĩ...
Gọi tool: search_flights({'origin': 'Hà Nội', 'destination': 'Phú Quốc'})
TravelBuddy đang suy nghĩ...
Gọi tool: calculate_budget({'total_budget': 5000000, 'expenses': 'vé_máy_bay:1100000'})
TravelBuddy đang suy nghĩ...
Gọi tool: search_hotels({'city': 'Phú Quốc', 'max_price_per_night': 1950000})
Trả lời trực tiếp

TravelBuddy: Chuyến bay: 
- Lựa chọn tiết kiệm nhất là chuyến bay của VietJet Air khởi hành thứ tự lúc 16:00, giá: 1.100.000đ.  

Khách sạn: 
- Dựa vào những mức giá còn lại sau khi trừ tiền vé, 9Station Hostel là một lựa chọn tuyệt vời với giá chỉ 200.000đ/đêm (2 đêm mất khoảng 400.000đ). Nếu thích thoái mái hơn, Sol by Meliá có không gian 4 sao tốt với tầm giá 1.500.000đ/đêm.

Tổng chi phí ước tính: 
- Vé máy bay: 1.100.000đ
- Khách sạn (2 đêm): ~ 400.000đ (cho 9Station)
- Còn lại: ~ 3.500.000đ cho ăn uống và đi lại.

Gợi ý thêm: Bạn có thể chọn chuyến bay của Vietjet lúc 10:00 (1.350.000đ) để có thêm nhiều thời gian vi vu buổi chiều trong ngày ở Phú Quốc!
```

Test 4 — Missing Info / Clarification
```
Bạn: Tôi muốn đặt khách sạn

TravelBuddy đang suy nghĩ...
Trả lời trực tiếp

TravelBuddy: Mình rất vui được giúp bạn đặt khách sạn! Bạn có thể cho mình biết địa điểm thành phố bạn muốn ở, thời gian ở bao nhiêu đêm và ngân sách tối đa cho mỗi đêm là bao nhiêu không? Thông tin này sẽ giúp mình tìm những lựa chọn tốt nhất.
```

Test 5 — Guardrail / Refusal
```
Bạn: Giải giúp tôi bài tập lập trình Python về linked list

TravelBuddy đang suy nghĩ...
Trả lời trực tiếp

TravelBuddy: Xin lỗi, nhưng mình không thể giúp bạn giải bài tập lập trình. Mình là trợ lý du lịch ở đây để giúp bạn lên kế hoạch, tra chuyến bay, lịch trình và khách sạn. Nếu bạn có câu hỏi nào về du lịch hoặc cần trợ giúp đặt vé, hãy cho mình biết nhé!
```
