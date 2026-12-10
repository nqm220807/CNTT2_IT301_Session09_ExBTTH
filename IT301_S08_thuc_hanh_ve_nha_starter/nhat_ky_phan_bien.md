# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp biên, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết, kết quả của test đó với bản của AI (xanh hay đỏ, dòng thông báo của pytest) và với bản em đã sửa.

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `remove_all` | Hai phần tử khớp liền nhau ở giữa (`["TB1", "TB2", "TB2", "TB3"]`); phần tử khớp ở cuối / nhiều phần tử khớp liên tiếp ở cuối (`["TB1", "TB2", "TB3"]`, `["TB1", "TB2", "TB2"]`); bảng rỗng và xóa hết toàn bộ bảng tin; kiểm tra cả `tail`, `tail.next` và `size`. | `test_em_remove_all_lien_nhau`, `test_em_remove_all_o_cuoi`, `test_em_remove_all_rong_va_het` | **Đỏ (2/3 fail):**<br>- `test_em_remove_all_lien_nhau`: `AssertionError` (chỉ xóa 1 `TB2`, bỏ sót `TB2` đứng liền sau).<br>- `test_em_remove_all_o_cuoi`: `AttributeError: 'NoneType' object has no attribute 'next'` (và không cập nhật `board.tail`).<br>- `test_em_remove_all_rong_va_het`: xanh. | **Sửa** | **Dòng 24:** `prev = prev.next` chạy vô điều kiện kể cả sau khi xóa `prev.next`, làm nhảy cóc phần tử khớp liền sau và làm `prev` thành `None` khi xóa node cuối.<br>**Thiếu cập nhật `tail` trước dòng 25:** không gán lại `board.tail` khi xóa ở cuối.<br>**Cách sửa:** đặt `prev = prev.next` vào nhánh `else:` và thêm `board.tail = prev` trước `return removed`. | **Xanh** cả 3 test (`to_text()`, `size`, `tail`, `tail.next` đều đúng). |
| `count_with_prefix` | Phần tử khớp ở đầu, ở cuối, hai phần tử khớp liền nhau, mọi phần tử đều khớp, không phần tử nào khớp, bảng rỗng. | `test_em_count_with_prefix_bien` | **Xanh** (đúng toàn bộ các trường hợp biên, duyệt 1 lượt $O(n)$, không làm đổi bảng tin). | **Giữ** | Không có lỗi; giữ nguyên toàn bộ hàm của AI. | **Xanh**. |
| `oldest` | Bảng tin rỗng (`NoticeBoard()`) và bảng tin 1 phần tử (`["TB1"]`). | `test_em_oldest_bang_rong` | **Đỏ:** `AttributeError: 'NoneType' object has no attribute 'value'` khi bảng tin rỗng (`board.tail` là `None`). | **Sửa** | **Dòng 41:** `return board.tail.value` truy cập thẳng `.value` mà không kiểm tra `board.tail is None`.<br>**Cách sửa:** thêm `if board.tail is None: return None` trước `return board.tail.value`. | **Xanh** (bảng rỗng trả `None`, bảng 1 phần tử trả `"TB1"`). |

Kết quả cuối cùng của `python -m pytest -q test_ai_bang_tin.py`: **9 passed** (4 test có sẵn của AI + 5 test `test_em_` em viết thêm).

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Bốn test AI viết chỉ thử các trường hợp thuận lợi (phần tử khớp nằm cách nhau và không nằm ở cuối như `["TB1", "KT2", "TB1", "TB3"]`, chỉ gọi `oldest` trên bảng khác rỗng) và không kiểm tra bất biến `board.tail`. Vì thiếu các trường hợp biên (hai phần tử khớp liền nhau, xóa node cuối, bảng tin rỗng), lỗi bỏ sót node, lỗi `AttributeError` và lỗi lệch `tail` đều không bị phát hiện.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Kiểm tra ba hàm `remove_all`, `count_with_prefix`, `oldest` trong `ai_bang_tin.py` với các trường hợp biên (rỗng, đầu, cuối, khớp liền nhau, khớp toàn bộ) và chỉ ra lỗi về `head`, `tail`, `size`.
- Chỗ không đồng ý và bằng chứng: Không chấp nhận kết luận ban đầu của AI rằng "chạy `test_ai_bang_tin.py` đều xanh là đã đúng". Bằng chứng là khi chạy 5 test biên mới trên bản gốc của AI, 3 test bị đỏ (`test_em_remove_all_lien_nhau` ra `AssertionError`, `test_em_remove_all_o_cuoi` ra `AttributeError: 'NoneType' object has no attribute 'next'`, `test_em_oldest_bang_rong` ra `AttributeError: 'NoneType' object has no attribute 'value'`).
