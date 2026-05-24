# phân tích in và output 
# input nhập lựa chọn menu số lượng chi nhánh số lớp học và số  số học viên em để kiểu dữ liệu là int số nguyên
# output sẽ ỉn ra tổng học viên từng chi nhánh chi nhánh có nhiều học viên nhất danh sách lớp dưới 10 học viên thông báo lỗi và thông báo không có lớp yếu
# đề xuất giải pháp 
# dùng while True để tạo menu chạy liên tục dùng if elif else để xử lý chức năng menu
# dùng vòng lặp for lồng nhau để duyệt chi nhánh và lớp học
# dùng while để validate số học viên
# dùng biến tổng để cộng dồn học viên từng chi nhánh
# dùng oán tử so sánh > để kiểm tra nếu tổng học viên hiện tại lớn hơn giá trị cũ thì cập nhật lại giá trị lớn nhất
# dùng cờ kiểm tra để xác định có lớp dưới 10 hay không
# vòng lặp menu chính
while True:

    # hiển thị menu hệ thống
    print("hệ thống thống kê học viên")
    print("1 nhập dữ liệu và xem báo cáo")
    print("2 hướng dẫn sử dụng")
    print("3 thoát chương trình")
    menu_choice = int(input("vui lòng chọn chức năng: "))
    if menu_choice == 1:
        branch_count = int(input("nhập số lượng chi nhánh: "))
        highest_total = 0
        highest_branch = ""
        for branch in range(1, branch_count + 1):
            print(f" chi nhánh {branch} ")
            class_count = int(input("nhập số lượng lớp học: "))
            total_students = 0
            has_low_class = False
            for classroom in range(1, class_count + 1):
                while True:
                    student_count = int(input(f"nhập số học viên lớp {classroom}: "))
                    if student_count < 0:
                        print("số học viên không hợp lệ vui lòng nhập lại")
                    else:
                        break
                total_students += student_count
                if student_count < 10:
                    has_low_class = True
                    print(f"lớp {classroom} có sĩ số dưới 10 học viên")
            print(f"tổng số học viên chi nhánh {branch}: {total_students}")
            if has_low_class == False:
                print("không có lớp nào dưới 10 học viên")
            if total_students > highest_total:
                highest_total = total_students
                highest_branch = f"chi nhánh {branch}"
        print(" kết quả tổng hợp ")
        print(f"{highest_branch} có nhiều học viên nhất với {highest_total} học viên")
    elif menu_choice == 2:
        print("hướng dẫn sử dụng ")
        print("nhập số lượng chi nhánh sau đó nhập số lớp học và số học viên từng lớp")
        print("nếu lớp dưới 10 học viên hệ thống sẽ cảnh báo")
    elif menu_choice == 3:
        print("thoát chương trình")
        break
    else:
        print("lựa chọn không hợp lệ vui lòng nhập lại")