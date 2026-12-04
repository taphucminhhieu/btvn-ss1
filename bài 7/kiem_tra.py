
customers = [
    {"code": "KH01", "spent": 1000000},
    {"code": "KH02", "spent": 2000000},
    {"code": "KH03", "spent": 1500000},
    {"code": "KH04", "spent": 1500001},
]


def above_average(customers):
    # Trả về (danh sách mã khách có tổng chi tiêu LỚN HƠN mức trung bình của gian hàng, số lần cộng).
    # Số lần cộng: mỗi lần cộng một khoản chi tiêu vào tổng tính là 1.
    result = []
    total = 0
    additions = 0
    spectral = []
    if len(customers) == 0:
        print('0 có dữ liệu')
        return result, additions

    for a in customers:
        total += a['spent']
        additions += 1

    average = total / len(customers)

    for b in customers:
        if b['spent'] > average:
            result.append(b['code'])

    for c in customers:
        if c['spent'] > 1.5 * average:
            spectral.append(c['code'])
            print(
                f"{c['code']} đốt tiền gấp 1,5lần")

    return result, additions


print("4 khách:", above_average(customers))
same = [{"code": "KH05", "spent": 500000}, {"code": "KH06", "spent": 500000}]
print("2 khách chi bằng nhau:", above_average(same))
print("Chưa có khách:", above_average([]))
for n in [100, 1000]:
    many = [{"code": f"KH{i}", "spent": i * 1000} for i in range(n)]
    print(f"{n} khách:", above_average(many)[1], "lần cộng")
