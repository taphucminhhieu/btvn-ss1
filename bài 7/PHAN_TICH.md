# Phân tích lỗi: báo cáo khách hàng chi tiêu cao

## 1. Mức trung bình tính bằng / và bằng //; hai lỗi làm KH03 bị chọn
do // là phép chia lấy số nguyên nên trung bình bị làm tròn xuống 
lỗi 2 làm do >= yêu cầu ép là dữ liệu lớn hơn trong khi code là >= gây ra nhầm lẫn
## 2. Số lần cộng của mã hiện tại
hiện tại đang có 16 bước thực hiện và cũng là 16 lần cộng .Hiện nó đang đếm spent mà trong dữ liệu đều có rồi làm bước này thừa 
nếu 
f(n) = 16 ; Big-O

## 3. Hai vòng lặp nối tiếp
     
| Vòng | Việc làm                                                                                      | Số lần cộng |
|---|                                                                                               ---|---|
| 1 |vòng 1 dùng để cộng 'spent' tổng giá cả lại và tự động để đếm sau khi cộng thì là 4 lần cộng    | | 4 lần cộng
| 2 |vòng 2 lọc những khoản chi tiêu > tbc vừa tính                                                  | | 0 lần cộng

Big-O sau khi sửa: 4 bước

## 4. Gian hàng chưa có khách
giả sử nếu gian hàng ko chưa có khách hàng thì phải có if sau khi cộng vòng 1 xong nếu số lượng mà = 0 thì lập tức trả thẳng về như cũ 
## 5. Tỉ lệ tăng khi n tăng 10 lần

|           | 100 khách | 1.000 khách | Tăng |
|---|---|---|---|
| Mã cũ     |  10000    |       100000|   100  |
| Mã mới    |  100      |  1000        | 10  |

## 6. Ước lượng với 200.000 khách
cũ: nếu 200.000 khách thì cũng 40000000 lần cộng
mới: nếu 200.000 khách thì cũng 200000 lần cộng 
## 7. Tri ân khách chi lớn hơn 1,5 lần mức trung bình
nếu như chỉ chi ân khách hàng chi tiêu gấp đôi 1m5 lần mức trung bình tháng thì nên tạo mới 1 vòng chứa việc lọc 1,5 lần, danh sách những người chi tiêu gấp 1,5 lần nữa  đó còn lại vẫn giữ như cũ 
