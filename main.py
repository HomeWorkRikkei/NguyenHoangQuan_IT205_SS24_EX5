"""
Class Attributes (Thuộc tính Lớp):
    service_charge: Lưu mức phụ phí dịch vụ chung (mặc định 0.0), chia sẻ cho tất cả đối tượng.

Instance Attributes (Thuộc tính Đối tượng):
    item_id: Mã món (Public).
    item_name: Tên món (Public).
    __base_price: Giá gốc (Private - Bảo mật bằng Name Mangling).
    __is_available: Trạng thái bán (Private - Bảo mật bằng Name Mangling, mặc định True).

Methods (Các Phương thức):
    __init__(self, item_id, item_name, base_price): Khởi tạo mã món, tên món và giá gốc (thông qua setter để kiểm tra). Trạng thái mặc định là True (Đang bán).
    Getters/Setters:
        @property và @base_price.setter cho thuộc tính __base_price. Logic kiểm tra ở Setter: Nếu giá tiền mới > 0 thì cập nhật, ngược lại in thông báo lỗi và giữ nguyên giá cũ.
        @property cho thuộc tính __is_available để đọc trạng thái an toàn.

    Instance Methods:
        toggle_availability(self): Đảo ngược trạng thái hoạt động của món (True <-> False).
        calculate_selling_price(self): Tính và trả về Giá niêm yết theo công thức: Giá gốc + (Giá gốc x Phụ phí).
    
    Class Methods:
        update_service_charge(cls, new_rate): Nhận tham số cls để cập nhật lại thuộc tính lớp service_charge cho toàn hệ thống.

    Static Methods:
        is_valid_item_id(item_code): Nhận chuỗi mã món độc lập, kiểm tra độ dài bằng 4, 2 ký tự đầu là chữ in hoa, 2 ký tự sau là số. Trả về True/False.
"""

class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name
        self.__is_available = True
        
        if base_price > 0:
            self.__base_price = base_price
        else:
            self.__base_price = 1000
            print("Giá khởi tạo không hợp lệ! Đặt mặc định là 1,000 VNĐ.")

    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
            print("Cập nhật giá gốc thành công!")
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    @property
    def is_available(self):
        return self.__is_available

    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) == 4 and item_code[:2].isalpha() and item_code[:2].isupper() and item_code[2:].isdigit():
            return True
        return False

    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate

    def toggle_availability(self):
        self.__is_available = not self.__is_available

    def calculate_selling_price(self):
        return self.__base_price + (self.__base_price * MenuItem.service_charge)


def main():
    menu_db = [
        MenuItem("CF01", "Cà Phê Đen", 30000),
        MenuItem("CF02", "Bạc Xỉu", 45000),
        MenuItem("TE01", "Trà Đào Cam Sả", 50000)
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
        print("1. Xem thực đơn & Giá niêm yết")
        print("2. Thêm món mới vào menu")
        print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
        print("4. Điều chỉnh giá gốc của món")
        print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
            if not menu_db:
                print("Thực đơn hiện tại đang trống.")
                continue
            for idx, item in enumerate(menu_db, 1):
                status_str = "Đang bán" if item.is_available else "HẾT HÀNG"
                selling_price = item.calculate_selling_price()
                print(f"{idx}. Mã: {item.item_id} | Tên: {item.item_name:<15} | Trạng thái: {status_str:<8} | Giá niêm yết: {selling_price:,.0f} VNĐ")

        elif choice == "2":
            print("\n--- THÊM MÓN MỚI VÀO MENU ---")
            item_id = input("Nhập mã món: ").strip()
            
            if not MenuItem.is_valid_item_id(item_id):
                print("\nMã món không hợp lệ!")
                print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01.")
                continue
                
            if any(item.item_id == item_id for item in menu_db):
                print("\nMã món đã tồn tại! Không thể thêm trùng lặp.")
                continue

            item_name = input("Nhập tên món: ").strip().title()
            try:
                base_price = int(input("Nhập giá gốc: ").strip())
                if base_price <= 0:
                    print("Giá gốc phải lớn hơn 0!")
                    continue
            except ValueError:
                print("Vui lòng nhập giá tiền hợp lệ!")
                continue

            new_item = MenuItem(item_id, item_name, base_price)
            menu_db.append(new_item)
            print("\nThêm món mới thành công!")

        elif choice == "3":
            print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
            item_id = input("Nhập mã món cần cập nhật: ").strip()
            
            item = next((i for i in menu_db if i.item_id == item_id), None)
            if not item:
                print("Không tìm thấy mã món này trong thực đơn!")
                continue

            item.toggle_availability()
            status_str = "ĐANG BÁN!" if item.is_available else "HẾT HÀNG!"
            print(f">> Đã cập nhật {item.item_name} thành {status_str}")

        elif choice == "4":
            print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
            item_id = input("Nhập mã món cần đổi giá: ").strip()
            
            item = next((i for i in menu_db if i.item_id == item_id), None)
            if not item:
                print("Không tìm thấy mã món này trong thực đơn!")
                continue

            try:
                new_price = int(input("Nhập giá tiền mới: ").strip())
            except ValueError:
                print("Vui lòng nhập số tiền hợp lệ!")
                continue

            item.base_price = new_price

        elif choice == "5":
            print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
            print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%")
            try:
                new_rate = float(input("Nhập phụ phí mới. Ví dụ 0.1 tương ứng 10%: ").strip())
                if new_rate < 0:
                    print("Phụ phí không được là số âm!")
                    continue
            except ValueError:
                print("Vui lòng nhập số thập phân hợp lệ!")
                continue

            MenuItem.update_service_charge(new_rate)
            print("Cập nhật phụ phí dịch vụ thành công!")

        elif choice == "6":
            print("\nCảm ơn bạn đã sử dụng hệ thống Rikkei Coffee!")
            break
        else:
            print("Chức năng không hợp lệ, vui lòng chọn lại từ 1 đến 6.")

if __name__ == "__main__":
    main()