so_luong_nhap = input("Nhập số lượng phiếu đăng ký: ")

if not so_luong_nhap.isdigit():
    print("Số lượng phiếu đăng ký không hợp lệ")
    print("Chương trình kết thúc.")
else:
    so_luong = int(so_luong_nhap)
    
    if so_luong <= 0:
        print("Số lượng phiếu đăng ký không hợp lệ")
        print("Chương trình kết thúc.")
    else:
        for i in range(1, so_luong + 1):
            print(f"\n--- Nhập phiếu đăng ký thứ {i} ---")
            chuoi_nhap = input("Nhập chuỗi dữ liệu: ")
            
            cac_phan = chuoi_nhap.split('|')
            
            if len(cac_phan) < 4:
                print("Dữ liệu đăng ký không hợp lệ. Bỏ qua phiếu này")
                continue
                
            ho_ten = cac_phan[0].strip()
            khoa_hoc = cac_phan[1].strip()
            ma_hv = cac_phan[2].strip()
            email = cac_phan[3].strip()
            
            if len(ma_hv) < 5:
                print("Mã học viên không hợp lệ. Bỏ qua phiếu này")
                continue
                
            if "@" not in email:
                print("Email không hợp lệ. Bỏ qua phiếu này")
                continue
                
            ho_ten_chuan = ho_ten.title()
            khoa_hoc_chuan = khoa_hoc.title()
            ma_hv_chuan = ma_hv.upper()
            email_chuan = email.lower()
            
            khoa_hoc_viet_hoa = khoa_hoc_chuan.upper().replace(" ", "-")
            ma_xac_nhan = f"{ma_hv_chuan}_{khoa_hoc_viet_hoa}"
            
            print("===== PHIẾU ĐĂNG KÝ ĐÃ CHUẨN HÓA =====")
            print(f"Học viên: {ho_ten_chuan}")
            print(f"Khóa học: {khoa_hoc_chuan}")
            print(f"Mã học viên: {ma_hv_chuan}")
            print(f"Email: {email_chuan}")
            print(f"Mã xác nhận: {ma_xac_nhan}")