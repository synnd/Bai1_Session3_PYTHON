# Biến total_budget = 0 được đặt bên trong vòng lặp for.
# Hệ quả: Mỗi khi vòng lặp chạy sang nhân viên mới, biến total_budget lại bị đưa về 0.
# Kết quả cuối cùng in ra sẽ chỉ là lương của người cuối cùng, chứ không phải tổng của cả 3 người.

# Code chỉnh sửa : đặt biến total_budget ra ngoài vòng lặp

print (" -- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG -- ")
# Khoi tạo chiếc hộp dựng tổng tiền
total_budget = 0

# Vòng Lập chạy 3 Lần dể nhập Lương cho 3 nhãn viên
for employee_number in range(1, 4):

    print("Đang xử ly nhan vien số", employee_number)
    # Nhập mức Lương
    salary = int(input(" Nhập mức Lương (VNĐ): "))

    # Thực hiện thao tac cong don tiền vao chiếc hộp
    total_budget = total_budget + salary

    # Sau khi nhập xong ca 3 người, in tổng tiền ra màn hình
    print(" KET QUA: TONG NGAN SACH CAN CHUAN BI LA:", total_budget, "VND")