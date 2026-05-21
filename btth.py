staff = int(input("Hãy nhập số lượng sinh viên: "))

for i in range(staff):
    print(f"Nhân viên thứ {i+1}: ")

    name = input("Nhập tên nhân viên: ")
    word_day = int(input("Ngày làm việc: "))

    if word_day < 0 or word_day > 22 :
        print("dữ liệu không hợp lệ")
        continue
    if word_day == 0:
        print("Nhân viên nghỉ toàn bộ")

    print("Biểu đồ ngày làm việc:")

    for j in range(1):
        for k in range(word_day):
            print("*", end="")
        print()

    if word_day >= 18:
        print("Làm chăm chỉ")
    elif word_day < 10:
        print("Làm việc ít")
    else :
        print("Làm việc bình thường")