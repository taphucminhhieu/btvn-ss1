# Phân tích lỗi: phát hiện đơn đặt trùng

## 1. Các cặp (i, j) cho kết quả "trùng" với 5 đơn mẫu

i	j	Hai đơn	Lý do sai (so với chính nó / đếm hai lần / đúng)	
0   0   DH3001 và DH3001 (SP01) tự so với chính nó
0   2   DH3001 và DH3003 (SP01) lần 1
1   1   DH3002 và DH3002 (SP02) tự so với chính nó
2   0   DH3003 và DH3001 (SP01) lần 2
2   2   DH3003 và DH3003 (SP01) tự so với chính nó
3   3   DH3004 và DH3004 (SP03) tự so với chính nó


## 2. Giá trị j bị bỏ sót và ví dụ
    -j không nhận giá trị thứ 5 , i cũng vậy (hiện tại là 8 bước cho mỗi vòng lặp , ấy vào thì có 16 bước do nó đang vòng trong vòng)	
    -nếu bây giờ tôi thay đơn cuối thì giả sử là đơn SP01 thì nó thừa ra 1 đơn và sẽ có 3 đơn SP01
## 3. Phạm vi đúng của vòng trong
để mà vừa không so sánh lại chính nó vừa mỗi cặp chỉ so một lần thì "for j in range(n - 1)" thì trong lúc nó chạy nếu mà trùng 1 dữ liệu thì +1 dữ liệu đó để sau không lặp lai dữ liệu đó lần nữa , thay là range(i+1,n)
   không bỏ sót đơn cuối thì cần "for i in range(n-1)" thay trong range là n không để nó chạy đủ 5 dữ liệu 
## 4. Số lượt vòng trong khi n = 5

| i | Các giá trị j | Số lượt |
|---|---|---|
| 0 |1,2,3,4    | 4|
| 1 |2,3,4      |3 |
| 2 |3,4        |2 |
| 3 |4          |1 |
| 4 |0 có       |0 |

Tổng: 10 ; công thức n(n - 1)/2 cho: n =5

## 5. Vì sao là O(n²)
Nếu mà dùng O(n) thì sai code do cái này không phải còn O n 2 là do cái này code đang vòng trong vòng nên nó nhân vao nhau

## 6. Tỉ lệ tăng khi n tăng 10 lần
so sánh 100 thì n tăng 4950 lần , 1000 thì là 499500 (áp dụng công thức từ thuật toán Big-O  On^2)
    chốt lại n tăng khaongr 100,9 lần
điều này cho thấy sự tăng trưởng nhanh của số lần so sánh rất nhanh 

## 7. Số lần so sánh với 100.000 đơn
Nếu 100000 đơn thì là 4999950000 lần 