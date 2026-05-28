# Chương trình hiện tại không bị lỗi cú pháp và vẫn chạy bình thường, tuy nhiên bị sai về mặt logic do biến total_students được đặt sai vị trí.
# Biến total_students đang được khai báo bên ngoài vòng lặp chi nhánh:
# total_students = 0
# Điều này làm cho tổng học viên của các chi nhánh sau bị cộng dồn luôn dữ liệu của các chi nhánh trước đó.
# Trace code:
# Chi nhánh 1:
# 30 + 25 + 28 = 83
# Hệ thống hiển thị 83 học viên vì ban đầu total_students = 0 nên kết quả đúng.
# Sau khi kết thúc Chi nhánh 1:
# total_students = 83
# Khi sang Chi nhánh 2, biến total_students không được reset về 0 mà vẫn giữ giá trị 83.
# Chi nhánh 2:
# 20 + 22 + 18 = 60
# Nhưng hệ thống tính:
# 83 + 20 + 22 + 18 = 143
# Nên kết quả hiển thị sai thành 143 học viên.
# Sau khi kết thúc Chi nhánh 2:
# total_students = 143
# Khi sang Chi nhánh 3, biến total_students tiếp tục giữ giá trị cũ là 143.
# Chi nhánh 3:
# 35 + 32 + 30 = 97
# Nhưng hệ thống tính:
# 143 + 35 + 32 + 30 = 240
# Nên kết quả hiển thị sai thành 240 học viên.
# Nguyên nhân chính là do biến total_students không được reset khi chuyển sang chi nhánh mới.

#code sửa
branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))
for branch in range(1, branch_count + 1):
    total_students = 0
    print(f"\nChi nhánh {branch}")
    for classroom in range(1, class_count + 1):
        student_count = int(
            input(f"Nhập số học viên lớp {classroom}: ")
        )
        total_students += student_count
    print(f"Chi nhánh {branch}: {total_students} học viên")