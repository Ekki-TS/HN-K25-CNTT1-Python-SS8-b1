account_name = ""
video_title = ""
video_description = ""
hashtag_list = []

while True:
    print("\n+================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK        |")
    print("+================================================+")
    print("|   1. Nhập và phân tích thông tin video         |")
    print("|   2. Chuẩn hóa tên tài khoản                   |")
    print("|   3. Kiểm tra tính hợp lệ của hashtag          |")
    print("|   4. Tìm kiếm và thay thế từ khóa trong mô tả  |")
    print("|   5. Thoát chương trình                        |")
    print("+================================================+")

    # input: nhập lựa chọn menu
    choice = input("> Mời bạn chọn chức năng (1-5): ").strip()

    if choice == '1':
        # input: nhập tên tài khoản
        account_name = input("Nhập tên tài khoản: ").strip()

        if account_name == "":
            print("Tên tài khoản không được rỗng")
            continue
        # input: nhập tiêu đề video
        video_title = input("Nhập tiêu đề video: ").strip().title()
        # input: nhập mô tả video
        video_description = input("Nhập mô tả video: ").strip()

        if video_description == "":
            print("Mô tả video không được rỗng")
            continue

        # input: nhập danh sách hashtag
        hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
        hashtag_list = [tag.strip() for tag in hashtags.split(",") if tag.strip() != ""]
        word_count = len(video_description.split())

        # output: hiển thị báo cáo thống kê
        print("\n===== BÁO CÁO THỐNG KÊ VIDEO =====")
        print("Tên tài khoản:", account_name)
        print("Tiêu đề video:", video_title)
        print("Mô tả video:", video_description)
        print("Độ dài mô tả:", len(video_description))
        print("Số lượng từ trong mô tả:", word_count)
        print("Danh sách hashtag:", hashtag_list)
        print("Số lượng hashtag:", len(hashtag_list))
        print("Mô tả viết thường:", video_description.lower())
        print("Mô tả viết hoa:", video_description.upper())

    elif choice == '2':
        if account_name == "":
            print("Chưa có tên tài khoản")
            continue
        # output: hiển thị tên tài khoản ban đầu
        print("Tên tài khoản ban đầu:", account_name)
        check_account_name = account_name.lower().strip()
        if not check_account_name.startswith("@"):
            check_account_name = "@" + check_account_name
        # output: hiển thị tên tài khoản sau chuẩn hóa
        print("Tên tài khoản sau khi được chuẩn hóa:", check_account_name)
    elif choice == '3':
        # input: nhập hashtag cần kiểm tra
        hashtag = input("Nhập hashtag cần kiểm tra: ").strip()
        if hashtag == "":
            print("Hashtag không được rỗng")
        elif not hashtag.startswith("#"):
            print("Hashtag phải bắt đầu bằng ký tự #")
        elif " " in hashtag:
            print("Hashtag không được chứa khoảng trắng")
        elif len(hashtag) < 2:
            print("Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #")
        elif not hashtag[1:].replace("_", "").isalnum():
            print("Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #")
        else:
            print("Hashtag hợp lệ")
            hashtag_list.append(hashtag)
            # output: hiển thị danh sách hashtag hiện tại
            print("Danh sách hashtag hiện tại:", hashtag_list)
    elif choice == '4':
        if video_description == "":
            print("Chưa có mô tả video")
            continue
        # input: nhập từ khóa cần tìm
        find_keyword = input("Nhập từ khóa cần tìm: ").strip()
        # input: nhập từ khóa thay thế
        replace_keyword = input("Nhập từ khóa thay thế: ").strip()
        if find_keyword in video_description:
            count_keyword = video_description.count(find_keyword)
            new_description = video_description.replace(find_keyword, replace_keyword)
            # output: hiển thị mô tả sau thay thế
            print("Mô tả sau khi thay thế:")
            print(new_description)
            # output: hiển thị số lần xuất hiện
            print("Số lần từ khóa xuất hiện:", count_keyword)
        else:
            print("Không tìm thấy từ khóa trong mô tả video")
    elif choice == '5':
        # output: thoát chương trình
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ!")