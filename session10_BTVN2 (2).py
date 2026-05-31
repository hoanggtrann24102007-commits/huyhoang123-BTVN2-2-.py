list_song= [
    "Nơi này có anh",
    "Making My Ways"]
while True:
    print("Menu Quản Lý Danh Sách Phát")
    print("1. Thêm bài hát vào danh sách")
    print("2. Xem danh sách phát")
    print("3. Xóa bài hát khỏi danh sách")
    print("4. Sắp xếp và trích xuất danh sách")
    print("5. Thoát")
    choose = int(input("Nhập lựa chọn của bạn: "))
    
    match choose:
        case 1:
            while True:
                print("Thêm bài hát")
                print("1. Chèn vào cuối dánh sách")
                print("2. Chèn vào vị trí cụ thể")
                choose_1 = int(input("Nhập lựa chọn : "))
                match choose_1:
                    case 1:
                        new_song = input("Nhập tên bài hát: ")
                        list_song.append(new_song)
                        print("Thêm thành công")
                        break
                    case 2:
                        new_song = input("Nhập tên bài hát: ")
                        song_idx = int(input("Nhập vị trí: "))
                        if song_idx < 0 or song_idx > len(list_song):
                            print("Vị trí không hợp lệ, hủy thao tác")
                        else:
                            list_song.insert(song_idx - 1, new_song)
                            print("Thêm thành công")
                            break
        case 2:
            if len(list_song) == 0:
                print("Danh sách phát hiện đang trống")
            else:
                print("Danh sách phát")
                for i in range (len(list_song)):
                    print(f"{i + 1}. {list_song[i]}")
        
        case 3:
            while True:
                print("Xóa bài hát")
                print("1. Xóa theo tên bài hát")
                print("2. Xóa theo số thứ tự")
                choose_3 = int(input("Nhập lựa chọn: "))
                match choose_3:
                    case 1:
                        song_name = input("Nhập tên bài hát muốn xóa: ")
                        if song_name not in list_song:
                            print("Không tìm thấy bài hát trong danh sách!")
                        else:
                            list_song.remove(song_name)
                            print("xóa thành công")
                            break
                    case 2:
                        song_idx = input("Nhập vị trí bài hát muốn xóa: ")
                        if song_idx < 1 or song_idx > len(list_song):
                            print("Không tìm thây bài hát")
                        else:
                            list_song.pop(song_name - 1)
                            print("Xóa thành công")
                            break
        case 4:
            while True:
                print("Sắp xếp và trích xuất danh sách")
                print("1. Sắp xếp danh sách theo bằng chữ cái A-Z")
                print("2. Hiển thị 3 bài hát đầu tiên")
                chooce_4 = int(input("Nhập lựa chọn: "))
                match chooce_4:
                    case 1:
                        list_song.sort()
                        print("Danh sách sau khi sắp xếp: ")
                        for i in enumerate(list_song, start=1):
                            print(f"{i}. {list_song}")
                        break
                    case 2:
                        print("3 bài hát đầu tiên:")
                        for i in enumerate(list_song, start=3):
                            print(f"{i}. {list_song}")
                        break
        case 5:
            print("Đang tắt")
            break
        case _:
            print("Lựa chọn không hợp lệ")