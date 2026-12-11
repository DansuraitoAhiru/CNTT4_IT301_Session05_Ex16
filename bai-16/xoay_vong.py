"""Xoay vòng danh sách tài xế ưu tiên tại điểm đón sân bay của GrabCar."""


def rotate_v1(drivers, k):
    """List MỚI sau khi xoay drivers sang trái k bước (k âm: sang phải); không sửa drivers."""
    result = drivers.copy()  # Tạo danh sách mới, không sửa danh sách gốc
    n = len(result)  # đếm số tài xế
    if n == 0:  # nếu danh sách không có tài xế
        return []  # trả về danh sách rỗng
    k = k % n  # tính số lượt xoay thực tế
    for i in range(k):  # lặp lại đúng số lượt cần xoay
        first = result.pop(0)  # lấy tài xế đầu tiên ra khỏi danh sách
        result.append(first)  # đưa tài xế đó xuống cuối danh sách
    return result  # trả lại danh sách mới sau khi xoay


def rotate_v2(drivers, k):
    """Cùng kết quả với rotate_v1, cài theo giải pháp thứ hai."""
    n = len(drivers)  # biến đếm số tài xế
    if n == 0: 
        return []
    k = k % n  # tính số lượt xoay thực tế
    first_part = drivers[:k]  # lấy k tài xế đầu tiên
    second_part = drivers[k:]  # lấy các tài xế còn lại
    result = second_part + first_part  # đưa phần sau lên trước phần đầu
    return result 


def next_round_message(drivers, k):
    """Thông báo lượt ưu tiên sau k lượt, dùng giải pháp đã chọn."""
    if len(drivers) == 0:
        return "Chưa có tài xế nào trong hàng." 
    result = rotate_v2(drivers, k) 
    first = result[0]  # lấy tài xế đứng đầu hàng
    next_drivers = result[1:3]  # lấy 2 tài xế đứng sau
    next_names = ", ".join(next_drivers)  # ghép tên thành một chuỗi, cách nhau bằng dấu phẩy
    return f"Sau {k} lượt, tài xế ưu tiên: {first}, tiếp theo: {next_names}"


if __name__ == "__main__":
    drivers = ["An", "Bình", "Chi", "Dũng", "Em"]
    print(rotate_v2(drivers, 2))
    print(next_round_message(drivers, 2))
    print(next_round_message(drivers, 7))
    print(next_round_message(drivers, -1))
    print(next_round_message([], 3))
    fleet = [f"TX{k}" for k in range(100000)]
    print(next_round_message(fleet, 99999), "| danh sách gốc:", fleet[0])