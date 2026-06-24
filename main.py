class RestaurantBill:
    def __init__(self, id, customer_name, table_number, food_amount, vat_rate, service_fee, discount):
        self.id = id
        self.customer_name = customer_name
        self.table_number = table_number
        self.food_amount = food_amount
        self.vat_rate = vat_rate
        self.service_fee = service_fee
        self.discount = discount
        self.total_bill = 0
        self.bill_type = ""
        self.calculate_total_bill()
        self.classify_bill()
        
    def calculate_total_bill(self):
        money_var = (self.food_amount * (self.vat_rate / 100))
        self.total_bill = (( self.food_amount + money_var + self.service_fee)) - self.discount
    def classify_bill(self):
        if self.total_bill < 500000:
            self.bill_type = "Nhỏ"
        elif self.total_bill < 2000000:
            self.bill_type = "Trung bình"
        elif self.total_bill < 5000000:
            self.bill_type = "Lớn"
        else:
            self.bill_type = "VIP"  
              
class RestaurantBillManager:
    def __init__(self):
        self.bills = []
    
    def validate_input(self, prompt, input_type = "str"):
        while True:
            user_input = input(prompt)
            if not user_input:
                print("Không được để trống")
                continue
            if input_type == "int":
                try:
                    value = int(user_input)
                    if value < 0 or value > 100:
                        print("Phải nằm trong khoảng từ 0 - 100")
                        continue
                    return value
                except ValueError:
                    print("Dữ liệu không hợp lệ")
            if input_type == "float":
                try:
                    value = float(user_input)
                    if value < 0:
                        print("Phải là số lớn hơn 0")
                        continue
                    return value
                except ValueError:
                    print("Dữ liệu không hợp lệ")
                    continue
            return user_input
    
    def show_all(self):
        if not self.bills:
            print("Hiện chưa có hoá đơn")
            return
        print(
            f"{'Mã hoá đơn' :<15}"
            f"{'Tên khách hàng':<18}"
            f"{'Số bàn':<10}"
            f"{'Tiền món ăn':<20}"
            f"{'Tỷ lệ VAT':<18}"
            f"{'Phí dịch vụ':<20}"
            f"{'Giảm giá':<15}"
            f"{'Tổng tiền hoá đơn':<23}"
            f"{'Phân loại hoá đơn'}"
        )    
        for bill in self.bills:
            print(
                f"{bill.id:<15}"
                f"{bill.customer_name:<18}"
                f"{bill.table_number:<10}"
                f"{bill.food_amount:<20}"
                f"{bill.vat_rate:<18}"
                f"{bill.service_fee:<20}"
                f"{bill.discount:<15}"
                f"{bill.total_bill:<23}"
                f"{bill.bill_type}"
            )
    
    def add_bill(self):
        bill_id = self.validate_input("Nhập id bạn cần thêm: ","str").strip().upper()
        for bill in self.bills:
            if bill_id.lower() == bill.id.lower():
                print("Id đã tồn tại")
                return
            
        name = self.validate_input("Nhập tên khách hàng: ","str")
        table_number = self.validate_input("Nhập số bàn: ","int")
        food_amount = self.validate_input("Nhập số tiền món ăn: ","float")
        vat_rate = self.validate_input("Nhập tỷ lệ VAT: ","int")
        service_fee = self.validate_input("Nhập phí dịch vụ: ","float")
        discount = self.validate_input("Nhập giảm giá: ","float")
        new_bill = RestaurantBill(
            bill_id,
            name,
            table_number,
            food_amount,
            vat_rate,
            service_fee,
            discount
        )       
        self.bills.append(new_bill)
        print("Đã thêm thành công")
        
    def update_bill(self):
        if not self.bills:
            print("Hiện chưa có hoá đơn") 
            return
        bill_id = self.validate_input("Nhập id bạn muốn cập nhật: ").strip().upper()   
        for bill in self.bills:
            if bill_id.lower() == bill.id.lower():
                print("Đã tìm thấy")
            bill.food_amount = self.validate_input(
                "Nhập tiền món ăn: ","float"
            )
            bill.vat_rate = self.validate_input(
                "Nhập tỷ lệ VAT: ","int"
            )
            bill.service_fee = self.validate_input(
                "Nhập phí dịch vụ: ","float"
            )
            bill.discount = self.validate_input(
                "Nhập giảm giá: ","float"
            )
            bill.calculate_total_bill()
            bill.classify_bill()
            print("Cập nhật hoá đơn thành công")
            
        print("Không tìm thấy")
        
    def delete_bill(self):
        if not self.bills:
            print("Hiện chưa có hoá đơn")
            return
        bill_id = self.validate_input("Nhập id cần xoá: ","str")
        for bill in self.bills:
            if bill_id.lower() == bill.id.lower():
                print("Đã tìm thấy")
                confirm = input("Bạn có chắc muốn xoá (Y/N): ").lower()
                if confirm == "y":
                    self.bills.remove(bill)
                    print("Xoá thành công")
                else:
                    print("Huỷ thao tác")
            else:
                print("Không tìm thấy hoá đơn cần xoá")     
                       
    def search_bill(self):        
        if not self.bills:
            print("Hiện chưa có hoá đơn")
            return
        keyword = self.validate_input("Nhập từ cần tìm: ","str").strip()
        found_name = []
        for bill in self.bills:
            if keyword.lower() in bill.customer_name.lower():
                found_name.append(bill)
            if not found_name:
                print("Không tìm thấy hoá đơn phù hợp")
            for bill in found_name:
                print(
                    f"{bill.id:<10}"
                    f"{bill.customer_name:<15}"
                    f"{bill.table_number:<10}"
                )
                
    
def menu():
    print("""==========MENU==========
1.Hiển thị danh sách hoá đơn bàn ăn
2.Thêm hoá đơn mới
3.Cập nhật hoá đơn
4.Xoá hoá đơn
5.Tìm kiếm hoá đơn
6.Thoát""")
def main():
    manager = RestaurantBillManager()
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        match choice:
            case "1":
                manager.show_all()
            case "2":
                manager.add_bill()
            case "3":
                manager.update_bill()
            case "4":
                manager.delete_bill()
            case "5":
                manager.search_bill()
            case "6":
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()