import datetime

ten_benh_nhan = input("Nhập tên bệnh nhân: ").strip()
năm_sinh = int(input("Nhập năm sinh: "))
so_ngay_benh = int(input("Nhập số ngày bị bệnh: "))
nhiet_do = float(input("Nhập nhiệt độ cơ thể (°C): "))
chi_phi_kham = float(input("Nhập chi phí khám: "))

nam_hien_tai = datetime.date.today().year

if (not ten_benh_nhan or năm_sinh < 1900 or năm_sinh > nam_hien_tai or 
    so_ngay_benh < 0 or nhiet_do < 35 or nhiet_do > 42 or chi_phi_kham < 0):
    print("Dữ liệu nhập vào không hợp lệ.")
    exit()

tuoi = nam_hien_tai - năm_sinh
phu_phi = 0.1 * chi_phi_kham
tong_chi_phi = chi_phi_kham + phu_phi

if nhiet_do >= 38.5 and so_ngay_benh > 3:
    tinh_trang = "Nguy hiểm"
elif nhiet_do >= 38.5:
    tinh_trang = "Sốt cao"
elif nhiet_do >= 37.5:
    tinh_trang = "Sốt nhẹ"
else:
    tinh_trang = "Bình thường"

if tinh_trang == "Nguy hiểm":
    if tuoi > 60:
        muc_do_uu_tien = "Cấp cứu"
    else:
        muc_do_uu_tien = "Ưu tiên cao"
else:
    muc_do_uu_tien = "Bình thường"

muc_chi_phi = "Cao" if tong_chi_phi > 500000 else "Thấp"

print("\n------- KẾT QUẢ -------")
print(f"Tên: {ten_benh_nhan}")
print(f"Tuổi: {tuoi}")
print(f"Nhiệt độ: {nhiet_do:.1f} °C")
print(f"Số ngày bệnh: {so_ngay_benh}")
print()
print(f"Tình trạng: {tinh_trang}")
print(f"Mức độ ưu tiên: {muc_do_uu_tien}")
print()
print(f"Tổng chi phí: {tong_chi_phi:.1f} VND")
print(f"Mức chi phí: {muc_chi_phi}")
