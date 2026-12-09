"""Chương trình menu dòng lệnh thẻ thành viên Highlands Coffee. Chạy: python main.py"""
from tich_diem import make_bills, money, total_points, count_big, largest, add_bill, tier


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def show_history(bills):
    """Chức năng 1: mỗi hóa đơn một dòng có số thứ tự, rồi "Điểm: <p> - Hạng: <hạng>"; rỗng in "Chưa có hóa đơn nào."."""
    count = 1
    def show(bills):
        nonlocal count
        if not bills:
            return 

        print(f"{count}. {bills[0]}")
        count+=1
        return show(bills[1:])
    show(bills)
    print(f"Điểm: {total_points(bills)} - Hạng: {tier(total_points(bills))}")
    
def add_menu(bills):
    amount = int(input("Số tiền hóa đơn (đồng): ").strip())
    if not add_bill(bills, amount):
        print('Số tiền phải là số nguyên từ 1.000 đến 5.000.000".')
        return
        
    price, point = add_bill(bills, amount)

    print(f"Đã thêm hóa đơn {money(price)}. Điểm mới: {point}.")

def count_menu(bills):
    """Chức năng 3: hỏi ngưỡng (số nguyên dương), in "Có <k> hóa đơn từ <ngưỡng> trở lên."."""
    threshold = int(input("Ngưỡng (đồng): ").strip())
    if threshold < 0:
        print("Lỗi: Ngưỡng phải là số nguyên dương")
    elif not (1000 < threshold < 5000000):
        print("Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000")

    count = count_big(bills, threshold)
    print(f"Có {count} hóa đơn từ {money(threshold)} trở lên.")
    
def largest_menu(bills):
    print(f"Hóa đơn lớn nhất: {largest(bills)}")

def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    bills = make_bills()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        match choice:
            case "1":
                show_history(bills)

            case "2":
                add_menu(bills)
            
            case "3":
                count_menu(bills)
                
            case "4":
                largest_menu(bills)
            
            case "5":
                print("Cảm ơn quý khách. Hẹn gặp lại!")
                return 

            case _:
                pass



if __name__ == "__main__":
    main()