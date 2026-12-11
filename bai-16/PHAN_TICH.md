# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `rotate_v1(drivers, k)` | ds tên tài xế (list), số lượt xoay hàng tài xế (int) | List mới sau khi xoay trái k bước | k = 0 hoặc chia hết cho số tài xế: giữ nguyên thứ tự; k âm lại xoay phải; list rỗng: [] |
| `rotate_v2(drivers, k)` | ds tên tài xế (list), số lượt xoay hàng tài xế (int) | List mới sau khi xoay trái k bước | k = 0 hoặc chia hết cho số tài xế: giữ nguyên thứ tự; k âm lại xoay phải; list rỗng: [] |
| `next_round_message(drivers, k)` | ds tên tài xế (list), số lượt xoay hàng tài xế (int) | Chuỗi thông báo gồm tài xế đầu và tối đa 2 người tiếp theo | List rỗng in "Chưa có tài xế nào trong hàng."; một tài xế thì phần tiếp theo để trống |

## 2. Giải pháp 1

Ý tưởng: Tạo một bản sao của danh sách, sau đó lặp lại thao tác lấy người đầu hàng đưa xuống cuối hàng, trước khi xoay, lấy k % n để tránh xoay thừa khi k lớn hơn số tài xế

Minh họa trên ví dụ ở mục 1: Hàng ban đầu: ["An", "Bình", "Chi", "Dũng", "Em"]
Với k = 2:
- Lần 1: An xuống cuối thành ["Bình", "Chi", "Dũng", "Em", "An"]
- Lần 2: Bình xuống cuối thành ["Chi", "Dũng", "Em", "An", "Bình"]

- Mã giả:
```text
Tạo bản sao của drivers
Nếu danh sách rỗng thì trả về []
Tính số lượt xoay thực tế = k % số tài xế

Lặp số lượt xoay thực tế:
    Lấy tài xế đầu danh sách
    Đưa tài xế đó xuống cuối danh sách

Trả về danh sách mới
```

## 3. Giải pháp 2

Ý tưởng: Không cần xoay từng lượt, chỉ tính vị trí bắt đầu rồi cắt danh sách thành hai phần, đổi vị trí hai phần để tạo danh sách mới

Minh họa trên ví dụ ở mục 1: Hàng ban đầu: ["An", "Bình", "Chi", "Dũng", "Em"]
Với k = 2:
- Tạo biến a lưu phần sau vị trí 2: ["Chi", "Dũng", "Em"]
- Tạo biến b lưu phần trước vị trí 2: ["An", "Bình"]
- Rồi để b + a là sẽ thành ["Chi", "Dũng", "Em", "An", "Bình"]

Mã giả:
```text
Nếu danh sách rỗng thì trả về []
Tính vị trí bắt đầu = k % số tài xế

Lấy phần từ vị trí bắt đầu đến cuối
Lấy phần từ đầu đến trước vị trí bắt đầu
Ghép hai phần lại

Trả về danh sách mới
```

## 4. Đo thời gian và số thao tác

Dùng timeit để đo hai giải pháp với k = n - 1

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---:|---:|---:|---:|
| 10000, k=9999 | 155ms | 61.9us | 49995000, lấy ct tính cs cộng n(n-1)/n | 20000, tính theo 2n |
| 20000, k=19999 | 1.11s | 149us | 199990000	 | 40000 |
| 40000, k=39999 | 4.87s | 396us | 799980000	 | 80000 |

Phiên bản Python và máy đo: Ver Python 3.14.5
Máy đo: Host Name:                 MSI
OS Name:                   Microsoft Windows 11 Home Single Language
OS Version:                10.0.22631 N/A Build 22631
OS Manufacturer:           Microsoft Corporation
OS Configuration:          Standalone Workstation
OS Build Type:             Multiprocessor Free
Registered Owner:          PC
Registered Organization:   
Product ID:                00356-24678-27041-AAOEM
Original Install Date:     25/07/2024, 2:51:30 CH
System Boot Time:          07/12/2026, 12:46:44 CH
System Manufacturer:       Micro-Star International Co., Ltd.
System Model:              Thin GF63 12VE
System Type:               x64-based PC
Processor(s):              1 Processor(s) Installed.
                           [01]: Intel64 Family 6 Model 154 Stepping 3 GenuineIntel ~2000 Mhz
BIOS Version:              American Megatrends International, LLC. E16R8IMS.10B, 24/05/2023
Windows Directory:         C:\Windows
System Directory:          C:\Windows\system32
Boot Device:               \Device\HarddiskVolume1
System Locale:             en-us;English (United States)
Input Locale:              en-us;English (United States)
Time Zone:                 (UTC+07:00) Bangkok, Hanoi, Jakarta
Total Physical Memory:     16.085 MB
Available Physical Memory: 4.177 MB
Virtual Memory: Max Size:  25.813 MB
Virtual Memory: Available: 7.500 MB
Virtual Memory: In Use:    18.313 MB

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n²) vì bài tăng theo cấp số cộng (n^2-n)/2 | O(n) vì mỗi lần cắt bao nhiêu phần tử là từng ấy bước sao chép, cắt n mất n bước  |
| Bộ nhớ phụ (Big-O) | O(n) | O(n) |
| Kết quả đo | Chậm hơn khi số tài xế tăng | Nhanh hơn khi số tài xế tăng |
| Dễ đọc, dễ bảo trì | Có dễ hiểu, dùng pop(0) để lấy phần tử đầu rồi lại đặt về cuối, nma có vẻ rất lằng nhằng và mất công | Ngắn gọn, dùng sẵn slice để cắt list, rồi nối lại |
| Phù hợp với bối cảnh | Không phù hợp khi có 100.000 tài xế | Phù hợp hơn |

Giải pháp được chọn và lý do:

Giải pháp 2 vì chỉ cần cắt và ghép danh sách một lần, thời gian cũng ít hơn 3 lần với gp 1, chỉ cần dùng slice, rồi dùng join ghép lại, cũng khá dễ hiểu

## 6. Chạy tay

Hàng ban đầu: ["An", "Bình", "Chi", "Dũng", "Em"], k = 7
Số lượt xoay thực tế: 7 % 5 = 2

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Ban đầu | An, Bình, Chi, Dũng, Em | An, Bình, Chi, Dũng, Em |
| Bước 1 | Bình, Chi, Dũng, Em, An | Chia tại vị trí 2: Chi, Dũng, Em / An, Bình |
| Bước 2 | Chi, Dũng, Em, An, Bình | Ghép hai phần: Chi, Dũng, Em, An, Bình |

Số tham chiếu phải dịch: giải pháp 1 là 8 (mỗi lần pop(0) dịch 4 tham chiếu, thực hiện 2 lần liền); giải pháp 2 là 0 tham chiếu vì chỉ tạo list mới bằng cách cắt và ghép
