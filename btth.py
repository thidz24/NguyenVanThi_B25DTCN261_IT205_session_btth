import random
# Nhập dữ liệu
name_patient = input("Nhập tên bệnh nhân: ")
sex = input("Nhập giới tính: ")
happy_birth_day = int(input("Nhập năm sinh: "))
where_your_number = input("Nhập số điện thoại: ")
please_give_address = input("Nhập email của bạn: ")
the_first_of_sympton = input("Nhập triệu chứng ban đầu: ")
please_give_me_the_price = float(input("Nhập chi phí khám: "))
random_number = random.randint(100,999)
patient_id = f"BN{happy_birth_day}{random_number}"

# In dữ liệu
print("---THẺ BỆNH NHÂN---")
print("Mã bệnh nhân:",patient_id)
print("Tên bệnh nhân", name_patient)
print("Giới tính:", sex)
print("Năm sinh:",happy_birth_day)
print("Email:",where_your_number)
print("Triệu chứng ban đầu:",the_first_of_sympton)
print("Chi phí khám: VND",please_give_me_the_price)