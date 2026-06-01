saving_accounts = [
    {"account_id": "STK001", "customer_name": "Nguyễn Văn An", "balance": 50000000, "term_months": 6, "interest_rate": 6.5, "status": "active"},
    {"account_id": "STK002", "customer_name": "Trần Thị Bình", "balance": 120000000, "term_months": 12, "interest_rate": 7.2, "status": "active"}
]

# Hàm tự chế kiểm tra số thực dương (Lãi suất) không dùng try-except
def is_valid_float(val_str):
    if val_str.count('.') <= 1 and val_str.replace('.', '', 1).isdigit():
        return float(val_str) > 0
    return False

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách | 2. Mở sổ | 3. Cập nhật | 4. Tất toán | 5. Tính lãi | 6. Rút trước hạn | 7. Thoát")
    choice = input("Nhập lựa chọn (1-7): ").strip()
    
    match choice:
        case "1":
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                for i, acc in enumerate(saving_accounts, 1):
                    print(f"{i}. Mã: {acc['account_id']} | Tên: {acc['customer_name']} | Gửi: {acc['balance']} | Kỳ hạn: {acc['term_months']}T | Lãi suất: {acc['interest_rate']}% | {acc['status']}")
                    
        case "2":
            acc_id = input("Nhập mã sổ: ").strip().upper()
            if any(acc["account_id"] == acc_id for acc in saving_accounts):
                print("Mã sổ tiết kiệm đã tồn tại!"); continue
                
            name = input("Nhập tên khách hàng: ").strip()
            if not name:
                print("Tên khách hàng không được để trống"); continue
                
            raw_bal = input("Nhập số tiền gửi: ").strip()
            raw_term = input("Nhập kỳ hạn (tháng): ").strip()
            if not raw_bal.isdigit() or not raw_term.isdigit() or int(raw_bal) <= 0 or int(raw_term) <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ"); continue
                
            raw_rate = input("Nhập lãi suất năm: ").strip()
            if not is_valid_float(raw_rate):
                print("Lãi suất không hợp lệ!"); continue
                
            saving_accounts.append({"account_id": acc_id, "customer_name": name, "balance": int(raw_bal), "term_months": int(raw_term), "interest_rate": float(raw_rate), "status": "active"})
            print(f"Mở sổ {acc_id} thành công!")

        case "3" | "4" | "5" | "6":
            acc_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            acc = next((a for a in saving_accounts if a["account_id"] == acc_id), None)
            
            if not acc:
                print("Không tìm thấy mã sổ tiết kiệm"); continue
            if choice != "4" and acc["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán"); continue
                
            match choice:
                case "3":
                    name = input("Nhập tên mới: ").strip()
                    if not name:
                        print("Tên không được để trống"); continue
                        
                    raw_bal = input("Tiền mới: ").strip()
                    raw_term = input("Kỳ hạn mới: ").strip()
                    if not raw_bal.isdigit() or not raw_term.isdigit() or int(raw_bal) <= 0 or int(raw_term) <= 0:
                        print("Số tiền gửi hoặc kỳ hạn không hợp lệ"); continue
                        
                    raw_rate = input("Lãi suất mới: ").strip()
                    if not is_valid_float(raw_rate):
                        print("Lãi suất không hợp lệ!"); continue
                        
                    acc.update({"customer_name": name, "balance": int(raw_bal), "term_months": int(raw_term), "interest_rate": float(raw_rate)})
                    print("Cập nhật thành công!")
                    
                case "4":
                    acc["status"] = "closed"
                    print(f"Tất toán sổ {acc_id} thành công!")
                    
                case "5":
                    interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
                    print(f"Tiền lãi dự kiến: {interest:,.2f} VND | Tổng nhận: {acc['balance'] + interest:,.2f} VND")
                    
                case "6":
                    raw_months = input("Nhập số tháng thực gửi: ").strip()
                    if not raw_months.isdigit() or int(raw_months) <= 0:
                        print("Số tháng thực gửi không hợp lệ!"); continue
                        
                    months = int(raw_months)
                    applied_rate = acc["interest_rate"] if months >= acc["term_months"] else 0.5
                    interest = acc["balance"] * applied_rate / 100 * months / 12
                    print(f"Lãi suất áp dụng: {applied_rate}% | Tiền lãi: {interest:,.2f} VND | Tổng nhận: {acc['balance'] + interest:,.2f} VND")

        case "7":
            print("Cảm ơn bạn đã sử dụng dịch vụ TechBank!"); break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")