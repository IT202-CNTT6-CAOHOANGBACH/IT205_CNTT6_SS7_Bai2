transaction = " nguyEN vAn a | PYTHON-01 | 15000000 | paid "

transaction_new = transaction.strip()

parts = transaction_new.split('|')

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].upper().strip()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print(f"Số tiền:{amount:,}VND")
print("Trạng thái:", status)

# Vì sao transaction.strip() không làm thay đổi trực tiếp chuỗi ban đầu?
# vì khi làm xong thì chưa gán giá trị mới

# Vì sao transaction.split("-") là sai?
# vì cái chưa có'-' trong chuỗi nên chưa thể phân tách thành mảng dc

# Sau khi tách bằng sai delimiter, dữ liệu trong parts bị lệch như thế nào?
# dữ liệu bị ko đồng đều bị tách tào lao

# Vì sao cần .strip() lại từng phần sau khi split()?
# vì nó sẽ tự động cách ra

# Vì sao cần chuyển amount từ chuỗi sang số trước khi định dạng tiền?
# vì nó đang ở kiểu srt nên cần chuyển sang int