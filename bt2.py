total_revenue = 0
avg_revenue = 0
aim_day = 0
for day in range(1,8) :
    revenue = int(input(f"Nhập doanh thu ngày {day} : "))

    # tổng doanh thu cả tuần 
    total_revenue += revenue

    # doanh thu trung bình mỗi ngày
    avg_revenue = total_revenue / 7

    #Đếm xem có bao nhiêu ngày có doanh thu đạt từ 5,000,000 VND trở lên.
    if revenue >= 5000000 :
        aim_day += 1
print("Tổng doanh thu : ",total_revenue)
print("Doanh thu trung bình mỗi ngày : ",avg_revenue)
print("Số ngày có doanh thu đạt từ 5,000,000 VND trở lên :  ", aim_day)