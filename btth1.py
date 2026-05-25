# Phân tích và thiết kế giải pháp (Bắt buộc)

# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.

# Đề xuất giải pháp: Cách sử các phương thức, hàm, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.

# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
# - Chuẩn hóa tiêu đề video trước khi lưu vào hệ thống
# - Kiểm tra độ dài mô tả video
# - Thống kê số lượng hashtag
# - Chuẩn hóa tên người dùng
# - Tìm kiếm và thay thế một từ khóa trong mô tả video

# input - Tên tài khoản người đăng video
# - Tiêu đề video
# - Mô tả video
# - Danh sách hashtag, cách nhau bởi dấu phẩy

# output thông báo ch người dungg khi điều khoản bị sai , - Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối
# - Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ
# - Mô tả sau khi loại bỏ khoảng trắng đầu và cuối
# - Độ dài mô tả video
# - Số lượng từ trong mô tả video
# - Danh sách hashtag sau khi chuẩn hóa khoảng trắng
# - Số lượng hashtag
# - Mô tả video được chuyển toàn bộ sang chữ thường
# - Mô tả video được chuyển toàn bộ sang chữ hoa


#  cách giải quyết : sử dụng vòng lặp cùng kiến thức về string method để xử lý 

# # Thực thi luồng:
#     Tạo menu , tạo một biến choice cho người dùng nhập lựa chọn , sử dụng match case để thực thi các lựa chọn ,đi sâu vào trong các lựa chọn thực hiện luồng sử lý 
#     choice = 1 thực hiện cho ngươi dùng nhập các trường dữ liệu , sau đó dùng string method và f string để hiện bản phân tích đã chính sửa theo đúng format 
#     case 2 Thực hiện chuẩn hóa tên tài khoản ta sử dụng các hàm strip() hay lower() và phương pháp cộng chuỗi để thực hiện 
#     case 3 cho người dùng nhập hashtag , ký tự đầu tiên phải là }"#" dùng câu điều kiện kết hợp với indexing hoặc slicing để ktra xem có đúng hay không kiểu tra trống cho chuỗi = "" hoặc dùng not + tên biến , sử dùn len() để kiểm tra số ký tự , sử dụng in hoặc hàm find() để tìm ta lỗi khoảng trắng , để tra các ký tự sau "#" phải là chữ số có  liền kề với "_" thì dùng đến isalnum() và replace() ban đầu ktra xem nếu có "_" thì chuyển về "" rồi sau đó duyệt chuỗi mới và kiểm tra bằng isalnum().
#     case 4 dùng in hoặc find để tìm từ khóa cần tìm xem có trong chuỗi hay không.
#     case 5 thoát 

# code 
name_acc = ""
video_title = ""
hashtag = ""
description = ""
while True:
    print("""
---------------------------------------------
HỆ THÔNG QUẢN LÝ NỘI DUNG TIKTOK            |
---------------------------------------------
1. Nhap va phan tich thong tin video        |
2. Chuan hoa ten tai khoan                  |
3. Kiem tra tính hợp lệ của hashtag         |
4. Tìm kiểm va thay the từ khoa trong mo tả |
5. Thoát chương trình                       |
---------------------------------------------
""")
    choice = ""
    choice = input("> Mời bạn chọn chức năng (1-5):")
    if choice.isdigit() == False:
        print("Lựa chọn không hợp lệ vui lòng chọn lại")
        continue
    else:
        choice = int(choice)
    match choice:
        case 1 : 
            
            while True :
                name_acc = input("Nhập tên tài khoản : ")
                if not name_acc.strip():
                    print("Tên tài khoản không được rỗng")
                else:
                    break
            video_title = input("Nhập tiêu đề video: ")
            
            while True: 
                description = input("Nhập mô tả video: ")
                if not description.strip():
                    print("Mô tả không được để trống")
                else:
                    break
            hashtag = input("Nhập hashtag ( cách nhau bởi dấu ,): ")

            print("Phân tích thông tin video")
            print(f"""
Tên tài khoản:{name_acc.strip()}
Tiêu đề video:{video_title.strip().title()}
Số lượng từ trong mô tả video: {len(description.strip().split())}
Độ dài mô tả video: {len(description.strip())} ký tự 
Danh sách hashtag: {hashtag.strip()}
Số lượng hashtag: {len(hashtag.strip().split(","))}
Mô tả video (hoa): {description.strip().upper()}
Mô tả video (thường): {description.strip().lower()}
""")
        case 2:
            if not name_acc.strip():
                print("Lỗi chưa có tên tài khoản !")
            else:
                print(f"Tên tài khoản ban đâu: {name_acc}")
                print(f"Tên tài khoản sau khi chuẩn hóa : @{name_acc.strip().lower()}")
        case 3:
            input_hashtag = input("Nhập hashtag muốn kiểm tra: ")
            while True:
                if not input_hashtag.strip():
                    print("Lỗi hashtag không được để trống")
                elif not input_hashtag.startswith("#"):
                    print("Lỗi hashtag phải bắt đầu bằng #")
                elif " " in input_hashtag:
                    print("Lỗi hashtag không được chứa khoảng trắng")
                elif len(input_hashtag) < 2:
                    print("Lỗi hashtag phải có ít nhất 2 ký tự ")
                elif input_hashtag[1:].replace("_","").isalnum():
                    print("Hashtag hợp lệ")
                    break
                else:
                    print("Lỗi:hashtag chứa kí tự không hợp lệ")
                input_hashtag = input("Nhập hashtag muốn kiểm tra: ")
        case 4:
            if not description.strip():
                print("Lỗi chưa có mô tả video")
            else:
                key_search = input("Nhập từ khoá cần tìm: ")
                if key_search in description:
                    new_key = input("Nhập từ khóa cần thay thế: ")
                    description = description.replace(key_search,new_key)
                    print(description.strip().lower())
                    print(f"Số lượng từ khóa tìm kiếm {description.count(key_search)}")
                else:
                    print("Không tìm thấy từ khóa cần tìm")
        case 5:
            print('Thoát chương trình')
            break
        case _: 
            print("Không hợp lệ vui lòng lựa chọn lại")