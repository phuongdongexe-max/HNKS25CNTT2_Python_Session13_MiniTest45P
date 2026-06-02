employees = [
    {'id': 101, 'name': 'Nguyen Van A', 'salary': 10.00}]

# employees = []

while True:
    print("""==== QUẢN LÝ NHÂN SỰ - STAFF MANAGAMENT ====
[1]. Thêm nhân viên mới
[2]. Danh sách nhân viên
[3]. Tìm kiếm nhân viên (Theo mã)
[4]. Xóa nhân viên khỏi hệ thống
[5]. Thoát chương trình""")
    print("=" * 50)
    choice = input("Mời bạn nhập chọn (1-5): ")
    
    match choice:
        case "1":
            while True:
                name = input("Nhập tên nhân viên: ").strip().title()
                if not name:
                    print("Tên nhân viên không được để trống")
                    continue
                if name:
                    break
            while True:
                salary = input("Nhập mức lương: ").strip()
                if not salary or float(salary) <= 0:
                    print("Mức lương sai yêu cầu, vui lòng nhập lại")
                    continue
                if salary:
                    break
            new_employee = {
                "id": 101 if len(employees) == 0 else employees[len(employees) - 1]['id'] + 1,
                "name": name,
                "salary": float(salary)
            }
            employees.append(new_employee)
            print(f'Thêm nhân viên thành công! ID: {new_employee['id']}')
            print("")
            
        case "2":
            print("Danh sách nhân viên")
            if len(employees) == 0:
                print("Danh sách nhân viên trống!!!")
                print("")
                continue
            for id, value in enumerate(employees, start = 1):
                print(f"ID: {value['id']} | TÊN NHÂN VIÊN: {value['name']} | LƯƠNG: {value['salary']}")
            print("")
            
        case "3":
            find_employee = int(input("Nhập id của nhân viên cần tìm: "))
            for id, value in enumerate(employees, start = 1):
                if value['id'] == find_employee:
                    print(f"ID: {value['id']} | TÊN NHÂN VIÊN: {value['name']} | LƯƠNG: {value['salary']}")
                else:
                    print("Không tìm thấy nhân viên trong danh sách!!!")
                    
        case "4":
            find_employee = int(input("Nhập id của nhân viên cần xóa"))
            for id, value in enumerate(employees, start = 1):
                if value['id'] == find_employee:
                    employees.pop(value['id'])
                    print("Xóa nhân viên thành công!!!")
                else:
                    print("Không tồn tại nhân viên này trong danh sách!!!")
                
        case "5":
            print("Đã thoát chương trình!!!")
            break
        
        case _:
            print("Lựa chọn không hợp lệ!!!\nVui lòng nhập lựa chọn (1-5)")