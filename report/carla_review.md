# Report review lô ảnh CARLA

Kịch bản của lô: xem [SCENARIO.md](../SCENARIO.md). Mỗi ảnh điền 3 dòng; ảnh thứ hai vẽ [nhãn mô phỏng](../labels_carla/README.md). Cuối file viết tổng kết cho cả lô.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Chập tối, trời u ám, đèn đường sáng nên cảnh khá rõ, không thấy vệt mưa; mặt đường chỉ hơi ẩm, phản chiếu yếu. Xe buýt nằm ngang giữa đường, cách khoảng 10–12 m, khớp S-01. Một người đi bộ (áo liền quần màu be) đi giữa hai bánh xe buýt, không bị che. Đường hoàn toàn vắng, không có xe con phía trước như kịch bản yêu cầu.
- Nhận xét nhãn: Box bus #1 (vis 0,99) và person #3 (vis 1,00) sát vật, mask khớp viền; box bus tính cả gương chiếu hậu bên phải nên hơi rộng. File có thêm 11 car và 3 person bbox = null (bị buýt che hoàn toàn): không dùng được cho train, nên lọc khỏi nhãn. Không thấy vật nào bị thiếu nhãn.
- Cần cải thiện kịch bản: Mưa 42 không tạo được vệt mưa thấy rõ: tăng precipitation lên 80–90 và precipitation_deposits/wetness lên 60–80 để mặt đường có vũng, phản chiếu. Đặt chiếc xe con phía trước nằm trong làn camera nhìn thấy (cách 15–20 m), không để nó bị buýt che.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Đêm, có đèn đường; mặt đường ướt, có phản chiếu ánh đèn khá rõ nhưng không thấy hạt mưa. Xe buýt bị đặt sai: bánh sau leo lên vỉa hè, đầu xe cắm xuyên vào bức tường đá bên phải (lỗi va chạm). Tán cây đè lên nóc xe. Người đi bộ đi ngay trước đầu xe, sát bánh trước.
- Nhận xét nhãn: Box bus #1 vis 0,94, phần nóc bị tán cây che đã được trừ khỏi mask, hợp lý. Box person #3 sát. Có 29 car và 10 person bị che hoàn toàn (bbox null): mật độ spawn cao nhưng không xuất hiện trong ảnh. Phần đầu xe xuyên tường vẫn được tính vào box bus: nên đánh dấu ảnh lỗi hình học.
- Cần cải thiện kịch bản: Khi spawn xe buýt phải kiểm tra va chạm với tường, vỉa hè (dùng waypoint làn đường, đặt yaw ~90° so với làn nhưng nằm gọn trong lòng đường). Loại frame này khỏi lô hoặc tạo lại.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Chập tối, nhiều cột đèn, có ngã tư và đèn giao thông phía xa. Mặt đường khô, gần như không thấy dấu hiệu mưa. Xe buýt nằm ngang đúng S-01. Người đi bộ đi phía trước bánh sau, hình người hơi nhoè/mờ như có motion blur. Không có xe con nào nhìn thấy.
- Nhận xét nhãn: Box bus #1 (0,99) và person #3 (1,00) sát vật. 5 car bị che hoàn toàn (null) cần lọc. Người bị nhoè nhưng nhãn vẫn đúng vị trí; có thể giữ làm mẫu khó (blur).
- Cần cải thiện kịch bản: Tăng mưa và wetness để mặt đường ướt thật sự. Thêm xe con chạy qua ngã tư phía sau để cảnh có mật độ, đúng yêu cầu ‘tối đa 40 xe’.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Đêm, đèn đường sáng phía sau tường. Xe buýt nằm chéo ở ngã ba, đuôi xe bị thân cây bên trái che một phần. Người đi bộ đứng sát thân cây, cạnh bánh sau, gần vỉa hè hơn là đang băng qua. Có một xe con màu đỏ phía sau bên phải. Mặt đường ướt nhẹ, không thấy mưa rơi.
- Nhận xét nhãn: Bus #1 vis 0,93 do thân cây che, mask đã trừ đúng phần cây. Person #3 (1,00) box sát. Car #16 (đỏ, vis 1,00) box sát và đúng lớp. 23 car + 11 person null cần lọc.
- Cần cải thiện kịch bản: Đặt người đi bộ ở giữa làn đường thay vì sát gốc cây để đúng tình huống băng qua. Có thể giữ ảnh vì có thêm xe con nhìn thấy, đây là điểm hiếm trong lô.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Chập tối, khu nhà cao tầng. Xe buýt quá gần (box rộng 713/960 px, ước chừng < 8 m, gần hơn mức 10–12 m của S-01) và bánh trước leo lên vỉa hè lát gạch, thân xe nghiêng, không tự nhiên. Người đi bộ đứng giữa hai bánh. Không thấy mưa; mặt đường khô.
- Nhận xét nhãn: Bus #1 (0,99) và person #3 (1,00) sát. Car #4 chỉ là một dải 77×5 px lộ dưới gầm xe buýt, vis 0,01: quá nhỏ, nên lọc (ngưỡng ví dụ vis < 0,1 hoặc cao < 20 px). 7 person và 2 car null.
- Cần cải thiện kịch bản: Giới hạn khoảng cách buýt 10–12 m đúng kịch bản và kiểm tra cả 4 bánh nằm trên mặt đường (không trên vỉa hè). Tạo lại frame này.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Đêm, khu nhà thấp, có cột đèn bên trái. Mặt đường có vệt ướt nhẹ. Xe buýt ngang đường, khoảng cách hợp lý. Người đi bộ đi phía trước bánh trước, quay về bên trái. Không có xe con nhìn thấy, đường vắng.
- Nhận xét nhãn: Bus #1 (0,98) và person #3 (1,00) sát vật, mask tốt. 8 car + 2 person null cần lọc. Không thiếu nhãn.
- Cần cải thiện kịch bản: Cảnh gần giống hệt ảnh 01, 03 (cùng góc, cùng tư thế buýt): đổi seed/điểm spawn sang đoạn đường khác của Town03 hoặc sang map khác để tăng đa dạng nền.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Đêm, toà nhà gạch đỏ bên phải, đèn giao thông phía xa. Mặt đường ướt rõ, có vệt phản chiếu đèn đỏ; đây là một trong số ít ảnh thấy hiệu ứng mưa. Xe con màu xanh đen đỗ bên trái, một xe khác lộ dưới gầm buýt. Người đi bộ trước bánh trước.
- Nhận xét nhãn: Car #12 (vis 0,94) box sát, đúng lớp. Car #7 chỉ lộ dưới gầm buýt, box 82×18 px vis 0,18: nên gắn cờ occluded hoặc lọc. Bus #1 (0,99), person #3 (1,00) tốt.
- Cần cải thiện kịch bản: Giữ ảnh này làm mẫu tốt. Có thể đặt xe con #7 lệch ra một chút để lộ một nửa thân, tạo ca che khuất một phần có ích hơn là chỉ lộ gầm.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Dưới cầu cạn/hầm, tường gạch men trắng, đèn huỳnh quang. Mặt đường ướt, phản chiếu mạnh. Xe buýt bị đặt sát tường, đầu xe gần như chạm tường. Người đi bộ đứng sát bánh sau, chồng lên bánh xe. Có bóng đỏ hắt lên trụ cầu bên trái.
- Nhận xét nhãn: Bus #1 (0,99), person #3 (1,00) sát. Car #2 chỉ là dải 38×9 px dưới gầm, vis 0,03: lọc. 13 car + 5 person null.
- Cần cải thiện kịch bản: Trong hầm thì mưa không rơi nên ảnh không đúng ‘đêm mưa’: loại các điểm spawn trong hầm/dưới cầu hoặc gắn tag riêng. Cách tường ít nhất 2 m để không xuyên tường.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Chập tối, khu nhà trắng có cục nóng điều hoà. Mặt đường ướt nhẹ. Xe buýt ngang đường, đầu xe sát tường nhà. Người đi bộ đi trước bánh trước, hướng sang trái. Không thấy xe con.
- Nhận xét nhãn: Bus #1 (0,99) và person #3 (1,00) sát. 2 car + 4 person null. Không thấy thiếu nhãn.
- Cần cải thiện kịch bản: Thêm xe con và người đi bộ trong vùng nhìn thấy; hiện tại cảnh chỉ có 2 vật nên chưa đạt mật độ của S-01.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Chập tối, khu ngoại ô có bãi cỏ, đường cong. Xe buýt đặt ở đoạn cong, bánh trước gần mép cỏ. Người đi bộ đứng ngay bánh sau, che một phần bánh. Mặt đường khô, gần như không có mưa.
- Nhận xét nhãn: Bus #1 (0,98) và person #3 (1,00) sát. Chỉ có 5 đối tượng (1 car + 2 person null). Không thiếu nhãn.
- Cần cải thiện kịch bản: Khu ngoại ô vắng không hợp với kịch bản đông người; chọn điểm spawn ở phố có vỉa hè và vạch qua đường. Tăng wetness.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Đêm, tường gạch, cây lá vàng, cột đèn cao. Mặt đường hơi ướt. Xe buýt ngang đường đúng S-01. Người đi bộ đi giữa hai bánh, gần bánh trước. Không có xe hay người khác.
- Nhận xét nhãn: Bus #1 (0,99), person #3 (1,00) sát vật. Chỉ 3 đối tượng trong file. Nhãn đầy đủ.
- Cần cải thiện kịch bản: Mật độ quá thấp so với ‘40 xe, 20 người’: kiểm tra lại script spawn (có thể spawn ở xa camera). Thêm người thứ hai khuất sau buýt như S-01 mô tả.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Chập tối, chung cư nhiều tầng bên phải. Xe buýt rất gần, chiếm gần hết khung (box 680 px). Người đi bộ đứng chồng lên bánh sau. Mặt đường khô, có ánh đèn pha hắt lên.
- Nhận xét nhãn: Bus #1 (0,98), person #3 (1,00) sát. 21 car + 13 person null — rất nhiều vật được spawn nhưng không xuất hiện. Không thiếu nhãn với vật nhìn thấy.
- Cần cải thiện kịch bản: Đẩy buýt ra xa hơn (10–12 m) để thấy cả hai đầu xe và nền phía sau. Đặt người cách bánh xe ~1 m để không bị chồng.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Đêm, cột đèn đôi, tường đá bên phải có quầng sáng trắng rất gắt (đèn pha xe hắt vào). Đầu xe buýt cắm vào tường đá. Mặt đường ướt, có phản chiếu. Phía sau đuôi buýt có một xe con nhỏ đang bật đèn.
- Nhận xét nhãn: Car #17 (23×29 px, vis 0,27) khớp chiếc xe sau đuôi buýt, nhỏ nhưng nhìn thấy: giữ và gắn occluded. Car #2 là dải 80×6 px dưới gầm, vis 0,03: lọc. Bus, person sát.
- Cần cải thiện kịch bản: Tránh đặt buýt xuyên tường. Quầng sáng trắng trên tường là ca ngược sáng tốt, có thể giữ thêm vài frame kiểu này.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Đêm, khu nhà phía sau tường, cột đèn bên trái. Có xe con đỏ bên phải bị cắt ở mép ảnh. Người đi bộ đi giữa hai bánh. Mặt đường ướt nhẹ.
- Nhận xét nhãn: Car #14 (vis 0,97) box sát nhưng bị cắt ở mép ảnh (truncated), nên gắn cờ truncated. Bus #1 (0,99), person #3 (1,00) sát. 20 car + 10 person null.
- Cần cải thiện kịch bản: Giữ ảnh. Có thể dịch camera để thấy trọn xe đỏ hoặc giữ làm ca truncated.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Đêm, tường đá lớn bên phải. Đầu xe buýt xuyên vào tường. Người đi bộ đứng sát đầu xe, gần tường, nửa người lẫn với bánh trước. Mặt đường ướt, có vệt phản chiếu.
- Nhận xét nhãn: Bus #1 (0,98) và person #3 (1,00) sát. File có 43 đối tượng, trong đó 30 car + 11 person null. Không thiếu nhãn với vật thấy.
- Cần cải thiện kịch bản: Lỗi xuyên tường lặp lại (02, 13, 15, 30): thêm bước kiểm tra bounding box buýt không giao với static mesh. Đưa người ra giữa làn.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Chập tối, nhà cổ bên trái, hàng rào cây xanh. Đầu buýt chồm lên vỉa hè. Ngoài người đi bộ chính (áo be) còn có người thứ hai: phụ nữ áo xanh lá đứng trên vỉa hè bên phải. Mặt đường có vệt ướt.
- Nhận xét nhãn: Person #7 (vis 1,00) box sát; person #3 sát. Bus #1 (0,98). Hai người khác nhau về dáng, quần áo: hiếm trong lô. Nhãn đầy đủ.
- Cần cải thiện kịch bản: Giữ ảnh. Cho người thứ hai đang bước xuống đường thay vì đứng yên để có thêm ca nguy hiểm.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Đêm, tường gạch, cây. Xe buýt rất gần. Người đi bộ ở đuôi xe, chồng lên bánh sau. Mặt đường có vệt ướt nhưng không có mưa rơi.
- Nhận xét nhãn: Bus #1 (0,98), person #3 (1,00) sát. Chỉ 3 đối tượng. Nhãn đủ.
- Cần cải thiện kịch bản: Mật độ quá thấp; đặt buýt xa hơn. Cho người băng qua ở giữa thân xe thay vì đứng sát đuôi.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Chập tối, hàng rào gỗ, cây xanh. Vạch kẻ mũi tên quay đầu trên đường. Xe buýt gần, người đi giữa hai bánh. Ánh đèn pha hắt trên mặt đường, đường hơi ướt.
- Nhận xét nhãn: Bus #1 (0,99), person #3 (1,00) sát. 14 car + 12 person null cần lọc.
- Cần cải thiện kịch bản: Thêm xe con phía trước như S-01 yêu cầu; hiện chưa thấy xe con nào.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Chập tối, ngã tư lớn có đèn tín hiệu, nhà gạch đỏ. Xe buýt ngang đường, xa vừa phải. Người đi bộ đứng giữa hai bánh, dáng đứng thẳng. Mặt đường ướt nhẹ, có phản chiếu.
- Nhận xét nhãn: Bus #1 (0,99), person #3 (1,00, box rộng chỉ 27 px nhưng cao 126 px) sát. 4 car null.
- Cần cải thiện kịch bản: Ngã tư rộng phù hợp để thêm xe chạy ngang và người qua đường: tăng số xe/người spawn trong bán kính 50 m quanh camera.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Dưới đường sắt trên cao, khu nhà cũ. Đầu xe buýt đâm vào trụ bê tông. Người đi bộ ở trước bánh trước. Mặt đường có mảng ướt.
- Nhận xét nhãn: Bus #1 (0,99), person #3 (1,00) sát. 9 car + 5 person null. Không thiếu nhãn.
- Cần cải thiện kịch bản: Kiểm tra va chạm với trụ cầu khi spawn buýt.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Chập tối, nền có cầu cạn và đèn tín hiệu. Có xe con màu đen (Tesla) bật đèn phía sau đuôi buýt bên trái. Người đi bộ đi trước bánh sau. Mặt đường ướt, có phản chiếu đèn.
- Nhận xét nhãn: Car #4 (vis 0,58) box sát phần nhìn thấy, gắn occluded. Car #2 là box 6×2 px vis 0,00: nhãn rác, lọc. Bus, person sát.
- Cần cải thiện kịch bản: Giữ ảnh. Đây là ca xe con khuất sau buýt rất tốt; nên tạo thêm frame tương tự cho người đi bộ ló ra sau buýt.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Hầm/dưới cầu, trụ bê tông lớn bên trái che đuôi buýt. Đèn huỳnh quang. Người đi bộ đi trước bánh trước. Mặt đường khô, không mưa (trong hầm).
- Nhận xét nhãn: Bus #1 vis 0,86 vì trụ che đuôi, mask đã trừ đúng. Person #3 (1,00) sát. 14 car + 5 person null.
- Cần cải thiện kịch bản: Không hợp ‘đêm mưa’ vì ở trong hầm; loại hoặc tách nhóm riêng. Trụ che là ca che khuất tốt nếu dùng ngoài trời.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Dưới cầu cạn, đèn vàng, nhà gạch đỏ, cửa kính xanh, ghế đá và bụi cây. Mặt đường khô, sáng. Xe buýt gần, người đi giữa hai bánh.
- Nhận xét nhãn: Bus #1 (0,98), person #3 (1,00) sát. Chỉ 3 đối tượng. Nhãn đủ.
- Cần cải thiện kịch bản: Ánh sáng vàng, không mưa: không đúng S-01. Đổi điểm spawn ra đường ngoài trời và tăng mưa.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Bãi đỗ/hầm tối, trụ bê tông lớn che giữa thân buýt. Người đi bộ đứng ngay trước trụ, trong bóng tối, gần như không nhìn thấy bằng mắt. Không mưa.
- Nhận xét nhãn: Bus #1 vis 0,66 do trụ che: hợp lý. Person #3 có vis 1,00 vì không bị vật che, nhưng thực tế người lẫn vào bóng tối, độ tương phản rất thấp. Visibility chỉ tính theo hình học, không tính độ sáng: nên gắn cờ ‘khó nhìn’ hoặc thêm chỉ số độ sáng.
- Cần cải thiện kịch bản: Giữ làm ca khó (người trong bóng tối), nhưng nên có thêm frame người đứng chỗ có đèn. Không dùng hầm cho kịch bản mưa.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Đêm, tối hơn các ảnh khác, có vạch qua đường (zebra) và bùng binh cỏ phía sau. Người đi bộ đi trước bánh trước, sát vạch qua đường: hợp kịch bản. Có xe con đỏ phía sau đầu buýt.
- Nhận xét nhãn: Car #6 (vis 0,46) box sát phần nhìn thấy. Car #2 box 3×3 px vis 0,00: lọc. Bus #1 (0,99), person #3 (1,00) sát.
- Cần cải thiện kịch bản: Giữ ảnh: có vạch qua đường và ánh sáng tối đúng ‘đêm’. Nên tạo thêm nhiều frame ở vị trí có vạch qua đường.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Dưới đường sắt trên cao, khu nhà cũ, đèn vàng. Mặt đường có mảng ướt. Xe buýt ngang đường, người đi trước bánh trước. Ở xa phía cuối đường dưới cầu có một xe rất nhỏ.
- Nhận xét nhãn: Car #4 có box chỉ 9×4 px (vis 1,00): quá nhỏ (dưới 20×20 px), nên lọc. Bus #1 (0,99), person #3 (1,00) sát. 1 car + 3 person null.
- Cần cải thiện kịch bản: Đặt xe con gần hơn (15–30 m) để có kích thước đủ dùng.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Rất tối, tường cao hai bên như ngõ hẹp. Xe buýt bị tường bên trái che phần đuôi. Người đi bộ đứng sát đuôi xe trong bóng tối, gần như không nhìn thấy. Mặt đường ướt nhẹ, có quầng đèn pha.
- Nhận xét nhãn: Bus #1 vis 0,80 (tường che), mask đúng. Person #3 vis 1,00 nhưng gần như không thấy bằng mắt do quá tối: cùng vấn đề ảnh 24. 6 car + 6 person null.
- Cần cải thiện kịch bản: Có thể giữ làm ca khó. Nên thêm đèn đường hoặc bật đèn pha xe ego để người không hoàn toàn chìm trong tối.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Chập tối, chung cư, ngã tư. Người đi bộ chính đứng sát đầu xe buýt; người thứ hai (áo kẻ ca rô) đứng trên vỉa hè bên phải. Mặt đường ướt nhẹ.
- Nhận xét nhãn: Person #29 (vis 1,00, 40×92 px) box sát. Person #3 sát. Bus #1 (0,98). Có 22 car + 13 person null.
- Cần cải thiện kịch bản: Giữ ảnh: có hai người khác nhau. Nên cho người thứ hai băng qua đường để tăng tính nguy hiểm.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Chập tối, ngã tư có đèn tín hiệu, cột điện trắng. Đầu buýt sát cột. Người đi bộ đi trước bánh sau. Mặt đường khô.
- Nhận xét nhãn: Bus #1 (0,98), person #3 (1,00) sát. 8 car + 2 person null.
- Cần cải thiện kịch bản: Thêm xe con phía trước và tăng mưa; cảnh hiện tại không có dấu hiệu mưa.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Đêm, tường đá bên phải có quầng sáng đèn pha gắt. Đầu xe buýt xuyên vào tường. Người đi bộ đi trước bánh trước. Mặt đường ướt, có phản chiếu ánh đỏ.
- Nhận xét nhãn: Bus #1 (0,98), person #3 (1,00) sát. Car #2 là dải 81×11 px dưới gầm, vis 0,09: lọc. 25 car + 9 person null.
- Cần cải thiện kịch bản: Lỗi xuyên tường giống ảnh 02, 13, 15: thêm kiểm tra va chạm khi spawn. Có thể giữ quầng sáng làm ca ngược sáng.

## Tổng kết cả lô

- 3 vấn đề lặp lại nhiều nhất: (1) Xe buýt đặt không thực tế: đầu xe xuyên tường/trụ hoặc leo vỉa hè ở ít nhất 8/30 ảnh (02, 05, 08, 13, 15, 16, 20, 30), và luôn cùng một tư thế ngang 90°, chính giữa khung. (2) Mưa gần như không thấy: không có ảnh nào thấy hạt mưa rơi, chỉ một số ảnh có mặt đường ướt phản chiếu (07, 13, 21, 30); 4 ảnh ở trong hầm/dưới cầu (08, 22, 23, 24) nên không thể có mưa. (3) Thiếu đa dạng và mật độ: cả 30 ảnh dùng cùng một người đi bộ (áo liền quần màu be), chỉ 2 ảnh có người thứ hai (16, 28); nhiều xe và người được spawn (tới 43 đối tượng/ảnh) nhưng gần như đều bị che (bbox null), chỉ 7 ảnh thấy xe con có vis ≥ 0,1 (04, 07, 13, 14, 21, 25, 26). Kèm theo đó là nhãn rác: các box xe chỉ lộ dưới gầm buýt với vis < 0,1 (05, 08, 13, 21, 25, 30) và box quá nhỏ (26).
- Tình huống còn thiếu: Người đi bộ ló ra từ sau xe buýt (có person null nhưng không frame nào bắt được lúc đang ló ra); trẻ em; nhóm nhiều người cùng băng qua; xe con đi ngược chiều/vượt buýt; mưa to thực sự có hạt mưa và nước đọng; sương mù; người đi xe hai bánh; các góc đặt buýt khác (chéo 30–60°, buýt đang chạy).
- Đề xuất kịch bản cho lần chạy sau: Giữ CARLA 0.9.16, nhưng: precipitation 42 → 85, precipitation_deposits 70, wetness 80, fog 12 → 25 ở một nửa lô; sun_altitude −8° → trộn −8° và −20°. Spawn buýt từ waypoint trên làn đường, khoảng cách 8–15 m, yaw ngẫu nhiên 60–120°, kiểm tra không giao với static mesh và cả 4 bánh trên mặt đường; loại các điểm trong hầm/dưới cầu. Người đi bộ: chọn ngẫu nhiên blueprint (gồm cả trẻ em), 1–4 người, có pha ‘khuất hoàn toàn → ló nửa người → ra hẳn’ sau buýt. Spawn 10–15 xe trong bán kính 50 m của camera, ít nhất 1 xe con trong làn trước mặt. Đổi map (Town03 + Town10HD + Town05) để nền không lặp lại. Hậu xử lý nhãn: bỏ bbox null, bỏ vật có vis < 0,1 hoặc box < 20×20 px, gắn cờ occluded khi vis < 0,7 và truncated khi chạm mép ảnh.
