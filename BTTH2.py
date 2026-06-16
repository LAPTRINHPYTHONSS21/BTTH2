import logging

# 1. Cấu hình Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# 2. Định nghĩa Custom Exceptions
class ItemNotFoundError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

# 3. Dữ liệu
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}
current_order = []

# 4. Các hàm xử lý
def display_menu():
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")

def add_to_order():
    code = input("Nhập mã đồ uống: ").upper().strip()
    try:
        if code not in DRINK_MENU:
            raise ItemNotFoundError(f"Code: {code}")
        
        qty_input = input("Nhập số lượng: ")
        if not qty_input.isdigit():
            logging.error("ValueError - Invalid quantity input")
            print("Vui lòng nhập số lượng là một số nguyên!")
            return
        
        qty = int(qty_input)
        if qty <= 0:
            raise InvalidQuantityError(f"Quantity: {qty}")
        
        current_order.append({"code": code, "name": DRINK_MENU[code]['name'], "price": DRINK_MENU[code]['price'], "quantity": qty})
        logging.info(f"Added {qty} of {code} to order.")
        print(f"Đã thêm {qty} x {DRINK_MENU[code]['name']} vào giỏ hàng.")
        
    except ItemNotFoundError as e:
        logging.warning(f"ItemNotFoundError - {e}")
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
    except InvalidQuantityError as e:
        logging.warning(f"InvalidQuantityError - {e}")
        print("Số lượng phải lớn hơn 0!")

def view_order():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return
    print("\n--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<6} | {'Tên đồ uống':<15} | {'Đơn giá':<8} | {'Số lượng':<8} | {'Thành tiền'}")
    print("-" * 65)
    total = 0
    for item in current_order:
        subtotal = item['price'] * item['quantity']
        total += subtotal
        print(f"{item['code']:<6} | {item['name']:<15} | {item['price']:,} | {item['quantity']:<8} | {subtotal:,} VNĐ")
    print("-" * 65)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

def checkout():
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return
    total = sum(item['price'] * item['quantity'] for item in current_order)
    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").lower()
    if confirm == 'y':
        print("Thanh toán thành công.")
        logging.info("Checkout successful")
        current_order.clear()
    else:
        print("Đã hủy thao tác thanh toán.")

# 5. Luồng chính
def main():
    while True:
        print("\n========== HIGHLANDS MINI POS ==========")
        print("1. Xem thực đơn | 2. Thêm món | 3. Xem giỏ hàng | 4. Thanh toán | 5. Thoát")
        choice = input("Chọn chức năng (1-5): ")
        if choice == '1': display_menu()
        elif choice == '2': add_to_order()
        elif choice == '3': view_order()
        elif choice == '4': checkout()
        elif choice == '5':
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc.")
            break

if __name__ == "__main__":
    main()
