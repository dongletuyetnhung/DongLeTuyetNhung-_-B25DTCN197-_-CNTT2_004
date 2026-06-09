list_orders = [{
    "id": "HD001",
    "name": "Ban phim Co Corsair",
    "price": 1800000,
    "number": 2,
    "voucher": 200000,
    "total_price": 3740000,
    "status": "lớn"
}]
def status_order(order_list) :
    if order_list >= 15000000 :
        return "cao cấp"
    elif order_list >= 5000000 :
        return "Lớn"
    elif order_list > 1000000 :
        return "vừa"
    else:
        return "nhỏ"
def VAT_order(price, number): 
    VAT = price * number
def total(price, number, sale_price) :
    sum_price = ((price * number) - sale_price) * 1.1
def read_order(order_list) :
    if len(order_list) == 0 :
        print("danh sách hóa đơn đang trống")
    for order in order_list :
        print(f"mã định danh hóa đơn: {order["id"]}| tên sản phẩm mua chính: {order["name"]}| đơn giá sản phẩm: {order["price"]}| số lượng sản phẩm mua: {order["number"]}| số tiền giảm giá: {order["voucher"]}| tổng tiền thực thanh toán: {order["total_price"]}| phân loại giá trị hóa đơn: {order["status"]}")
def create_order(order_list) :
    id = input("nhập mã hóa đơn mới: ")
    if id == "" :
        print("mã hóa đơn không được để trống")
    flag = False
    for order in order_list :
        if order["id"] == id :
            flag = True
            print("mã hóa đơn đã tồn tại")
            break
    if flag == False :
        name = input("nhập tên sản phẩm: ")
        if name == "" :
            print("tên sản phẩm không được để trống")
        number = int(input("số lượng sản phẩm: "))
        if number < 0 :
            print("số lượng sản phẩm không hợp lệ")
        price = int(input("nhập đơn giá sản phẩm: "))
        if price < 0 :
            print(" đơn giá sản phẩm không hợp lệ")
        sale_price = int(input("số tiền giảm giá: "))
        if sale_price < 0 :
            print("số tiền giảm giá không hợp lệ")
        sum =  total(price, number, sale_price)
        status = status_order(sum)
        new_order = [{
            "id": id,
            "name": name,
            "price": price,
            "number": number,
            "voucher": sale_price,
            "total_price": sum,
            "status": status
        }] 
        order_list.append(new_order) 
def update_order(order_list) :
    update_id = input("nhập mã hóa đơn cần cập nhật: ")
    flag = False 
    for order in order_list :
        if order["id"] == update_id :
            flag = True
            update_price = int(input("nhập đơn giá: "))
            update_number = int(input("nhập số lượng sản phẩm: "))
            update_voucher = int(input("nhập số tiền giảm giá: "))
            sum =  total(update_price, update_number, update_voucher)
            status = status_order(sum)
            order["id"] = update_id
            order["price"] = update_price
            order["number"] = update_number
            order["voucher"] = update_voucher
            order["total_price"] = sum
            order["status"] = status
            break
    if flag == False :
        print ("mã đơn hàng không tồn tại")
def remove_order(order_list) :
    remove_id = input("nhập mã đơn hàng cần xóa: ")
    flag = False 
    for order in order_list :
        if order["id"] == remove_id :
            sure = input("bạn có chắc muốn hủy và xóa đơn hàng này không? (y/n): "). upper()
            if sure == "Y" :
                order_list. remove(order)
            else :
                break
    if flag == False :
        print("mã đơn hàng không tồn tại")

def search_order(order_list): 
    search_id = input("nhập mã hóa đơn cầm tìm kiếm: ")
    flag = False
    for order in order_list :
        if order["id"] == search_id :
            flag = True 
            print(f"{order["id"]}| {order["name"]}| {order["price"]}| {order["number"]}| {order["total_price"]}| {order["status"]}")
            break
    if flag == False :
        print("mã hóa đơn không tồn tại")
          
            
        
def main() :
    while True :
        choice = input("""
            -------------MENU--------------
            1. hiển thị danh sách hóa đơn
            2. lập hóa đơn mới tại quầy
            3. cập nhật thông tin hóa đơn
            4. hủy hóa đơn lỗi
            5. tìm kiếm hóa đơn
            6. thống kê phân loại doanh thu
            7. phân loại hóa đơn tự động
            8. thoát chương trình
            mời bạn nhập lựa chọn (1-8): """)
        if choice == "1" :
            read_order(list_orders)
        if choice == "2" :
            create_order(list_orders)
        if choice == "3":
            update_order(list_orders)
        if choice == "4": 
            remove_order(list_orders)
        if choice == "5" :
            search_order(list_orders)
        if choice == "8" :
            print("thoát chương trình")
            break
main()