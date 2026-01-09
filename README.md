# Tool Tự Động Đánh Giá Giảng Viên (automatically-evaluate-teachers)

Tool giúp sinh viên trường ĐH Giao thông Vận tải tự động điền phiếu khảo sát đánh giá giảng viên trên hệ thống SIS một cách nhanh chóng. Tool hỗ trợ đăng nhập tự động qua Microsoft, xử lý mã sinh viên, và đánh giá hàng loạt các môn học chưa hoàn thành.

## 1. Yêu cầu hệ thống

Trước khi cài đặt, hãy đảm bảo máy tính của bạn đã có:
*   **Python** (phiên bản 3.7 trở lên). Tải tại: [python.org](https://www.python.org/downloads/)
    *   *Lưu ý khi cài: Nhớ tích vào ô "Add Python to PATH".*
*   **Trình duyệt Google Chrome** (phiên bản mới nhất).
*   Kết nối Internet ổn định.

## 2. Cài đặt

Để tránh xung đột thư viện với máy tính, chúng ta sẽ cài đặt trong môi trường ảo (Virtual Environment).

1.  Mở thư mục chứa code (ví dụ: `automatically-evaluate-teachers`).
2.  Mở **Command Prompt (CMD)** hoặc **Terminal** tại thư mục này.
3.  Tạo môi trường ảo:
    ```bash
    python -m venv venv
    ```
4.  Kích hoạt môi trường ảo:
    *   **Windows:**
        ```bash
        .\venv\Scripts\activate
        ```
    *   *(Khi kích hoạt thành công, bạn sẽ thấy chữ `(venv)` ở đầu dòng lệnh).*

5.  Cài đặt các thư viện cần thiết:
    ```bash
    pip install -r requirements.txt
    ```

*(Nếu lệnh trên báo lỗi pip không tồn tại, hãy kiểm tra lại việc cài đặt Python).*

## 3. Lưu ý về phiên bản Chrome (Quan trọng)

Tool này sử dụng thư viện `webdriver-manager` nên **đã tự động xử lý** việc tương thích phiên bản Chrome.
*   **Người khác dùng:** Chỉ cần máy họ có cài Google Chrome là được, tool sẽ tự tải Driver phù hợp.
*   **Chrome tự update:** Khi Chrome cập nhật lên bản mới, tool sẽ tự động phát hiện và tải Driver mới nhất về. Bạn **KHÔNG CẦN** phải làm gì thủ công.

Tuy nhiên, nếu một ngày tool báo lỗi liên quan đến Driver, hãy chạy lệnh sau để cập nhật thư viện hỗ trợ:
```bash
pip install --upgrade webdriver-manager selenium
```

## 4. Cách sử dụng

1.  Tại cửa sổ Terminal (CMD), chạy lệnh:

```bash
python main.py
```

2.  Tool sẽ yêu cầu nhập thông tin tài khoản SIS của bạn:
    *   **Email:** Nhập đầy đủ email sinh viên (ví dụ: `kien222630547@lms.utc.edu.vn`).
    *   **Password:** Nhập mật khẩu (Mật khẩu sẽ bị ẩn khi gõ để bảo mật, bạn cứ gõ bình thường rồi nhấn Enter).

3.  **Quan sát Tool tự chạy:**
    *   Tool sẽ tự mở Chrome lên.
    *   Tự động đăng nhập vào SIS (nếu có hỏi 2FA trên điện thoại, bạn xác nhận như bình thường).
    *   Tự động vào mục Khảo sát -> Click vào Banner màu đỏ ("Lấy ý kiến phản hồi...").
    *   Tìm và chọn lần lượt các môn có trạng thái **"Chưa đánh giá"**.
    *   Điền form đánh giá (Mức độ 4 và 5 xen kẽ).
    *   Tự động nhấn Gửi và chuyển sang môn tiếp theo.

## 5. Các tính năng thông minh (V16)

*   **Xử lý Alert "Mã sinh viên":** Nếu web hiện thông báo lỗi chưa nhập mã, tool sẽ tự động đóng thông báo và điền lại mã sinh viên cho bạn.
*   **Smart Loop:** Tool tự động ghi nhớ các môn vừa làm xong để không đánh giá lại (tránh trường hợp web chưa kịp cập nhật trạng thái "Đã hoàn thành").
*   **Aggressive ID Fill:** Tool có khả năng tìm và điền mã sinh viên vào bất kỳ ô nhập liệu nào xuất hiện nếu bị chặn (Fix lỗi mất session).

## 6. Lưu ý / Xử lý lỗi

*   **Lỗi 2FA:** Nếu tài khoản của bạn bảo mật 2 lớp, hãy cầm sẵn điện thoại để bấm xác nhận ngay khi tool đăng nhập.
*   **Tool đứng im:** Nếu tool đứng im quá lâu ở bước chọn Dropdown, hãy thử click chuột vào cửa sổ Chrome để "đánh thức" nó hoặc check xem mạng có lag không.
*   **Lỗi "Không tìm thấy nút Gửi":** Do giao diện web có thể thay đổi tùy môn học hoặc khoa, nếu gặp lỗi này hãy chụp ảnh màn hình và báo lại để cập nhật code.
*   **Thoát Tool:** Để dừng tool bất cứ lúc nào, quay lại cửa sổ đen (CMD) và nhấn `Ctrl + C`.

---
*Tool được xây dựng để hỗ trợ sinh viên, vui lòng sử dụng đúng mục đích!*
