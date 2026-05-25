student_name = " nguYEn vAn a "
student_code = " rk-001-python "
email = " Student01@GMAIL.COM "

student_name.strip()
student_name.title()

student_code.strip()
student_code.upper()

email.strip()
email.lower()

print("Ho tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)


# Phân tích lỗi 
'''
(1) Phân tích lỗi
chuỗi (string) là immutable (bất biến)
--> Các phương thức như .strip(), .title(), .upper(), .lower() 
Không sửa trực tiếp chuỗi gốc mà trả về chuỗi mới 

Chính vì vậy student_name.strip() chỉ tạo ra chuỗi mới đã xóa khoảng trắng nhưng không gán lại nên kết 
quả bị bỏ qua 

Vì sao student_name.title() không tạo ra kết quả "Nguyen Van A" trong chương trình hiện tại? 
vì sutdent_name>title chỉ trả về chuỗi mới mà không gán lại nên không ra kết quả "Nguyen Van A"



'''

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

# chuẩn hóa dữ liệu
student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

# hiển thị kết quả
print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)