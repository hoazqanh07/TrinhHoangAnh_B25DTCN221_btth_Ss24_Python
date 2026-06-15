class Drink:
    def __init__(self, code, name, price):
        self.code = code
        self.name = name
        self.__price = price
        self.is_available = True

    @property
    def price(self):
        return self.__price

    def toggle_available(self):
        self.is_available = not self.is_available

menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def hien_thi_menu():
    print("\n--- DANH SÁCH ĐỒ UỐNG ---")
    print(f"{'Mã món'} | {'Tên món'} | {'Giá bán'} | {'Trạng thái'}")

    for drink in menu:
        trang_thai = "Đang bán" if drink.is_available else "Ngừng bán"
        print(f"{drink.code} | {drink.name} | {drink.price} | {trang_thai}")
        
def them_do_uong():
    code = input("Nhập mã món: ").strip()
    for drink in menu:
        if drink.code == code:
            print("Mã món đã tồn tại trong hệ thống!")
            return
    name = input("Nhập tên món: ").strip()
    try:
        price = float(input("Nhập giá bán: "))
        if price <= 0:
            print("Giá bán không hợp lệ!")
            return

        new_drink = Drink(code, name, price)
        menu.append(new_drink)
        
        print(f"Thành công: Đã thêm món {name} vào thực đơn!")
    except ValueError:
        print("Giá bán không hợp lệ!")

def cap_nhat_trang_thai():
    code = input("Nhập mã món cần cập nhật: ").strip()
    for drink in menu:
        if drink.code == code:
            drink.toggle_available()

            trang_thai = (
                "Đang bán"
                if drink.is_available
                else "Ngừng bán")

            print(f"Đã cập nhật trạng thái món {code}.")
            print(f"Trạng thái hiện tại: {trang_thai}")
            return
    print("Không tìm thấy món có mã này!")


while True:
    print(""" 
        === HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE === 
                1. Xem danh sách đồ uống
                2. Thêm đồ uống mới
                3. Cập nhật trạng thái kinh doanh
                4. Thoát chương trình
        ==============================================""")
    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        hien_thi_menu()
    elif choice == "2":
        them_do_uong()
    elif choice == "3":
        cap_nhat_trang_thai()
    elif choice == "4":
        print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
        break
    else:
        print("Lựa chọn không hợp lệ!")