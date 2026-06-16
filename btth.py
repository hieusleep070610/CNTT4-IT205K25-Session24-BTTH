
class Drink:
    def __init__(self,code ,name,price):
        self.code = code
        self.name = name
        self.__price = price 
        self.is_available = True
    @property
    def get_price(self):
        return self.__price    
    def toggle_available(self):
        self.is_available = not self.is_available

menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]

def display():
    print("--- DANH SÁCH ĐỒ UỐNG ---")
    print(f"{'Mã món':<8} | {'Tên món':<20} | {'Giá bán':<10} | Trạng thái")
    print("-" * 50)
    for drink in menu:
        print(f"{drink.code:<8} | {drink.name:<20} | {drink.get_price:<10} | {"Đang bán" if drink.is_available else "Ngừng bán"}")

def add_drink():
    drink_id = input("Nhập mã đồ uống:")
    for drink in menu:
        if drink.code == drink_id:
            print("Mã món đã tồn tại trong hệ thống! ")
            return

    name = input("Nhập tên đồ uống:")
    try:
        price = float(input("Nhập giá bán của đồ uống:"))
        if price <= 0:
            print("Giá bán phải lớn hơn 0")
            return
    except ValueError:
        print("Giá bán không hợp lệ")
        return
    new_drink = Drink(drink_id,name,price)
    menu.append(new_drink)
    print(f"Thành công: Đã thêm món {name} vào thực đơn")
def update_drink():
    found = False 
    drink_id = input("Nhập mã đồ uống:")
    for drink in menu:
        if drink.code == drink_id:
            drink.toggle_available()
            print(f"Đã cập nhật trạng thái món {drink_id}")
            print(f"Trạng thái hiện tại:{"Đang bán" if drink.is_available else "Ngừng bán"}")
            found = True
            break
    if found == False:
        print("Không tìm thấy món có mã này")

while True:
    choice = input("""=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===

1. Xem danh sách đồ uống
2. Thêm đồ uống mới
3. Cập nhật trạng thái kinh doanh
4. Thoát chương trình

==============================================
Chọn chức năng (1-4):""")
    match choice:
        case '1':
            display() 
        case '2':
            add_drink()
        case '3':
            update_drink()
        case '4':
            print("Cảm ơn bạn đã sử dụng hệ thống quản lý thực đơn Rikkei Coffee!")
            break
        case _:
            print("Lựa chọn không hợp lệ")
