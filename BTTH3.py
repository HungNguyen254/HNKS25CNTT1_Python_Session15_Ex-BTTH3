available_seats = 50 
flight_revenue = 0.0 
base_price = 2000.0 
def caculate_ticket(amount,rank):
    global base_price
    global flight_revenue
    if rank == 1:
        price = amount * base_price
        vat_price = price * 0.05 
        actual_price = price + vat_price
        flight_revenue += actual_price
        print(f'Tạm tính:{price}')
        print(f'Phí dịch vụ(5%): {vat_price}')
        print(f'Tổng thanh toán:{flight_revenue}')
        return flight_revenue
    elif rank == 2:
        price = amount * (base_price*1.5)
        vat_price = price * 0.05
        actual_price = price + vat_price
        flight_revenue += actual_price
        print(f'Tạm tính:{price}')
        print(f'Phí dịch vụ(5%): {vat_price}')
        print(f'Tổng thanh toán:{flight_revenue}')
        return flight_revenue
def check_sit(amount):
    global available_seats
    if amount > available_seats:
        print('Lỗi,Không đủ chỗ ngồi')
        return main()
def buy_ticket():
    global base_price
    global available_seats
    amount_ticket = int(input('Nhập số lượng vé muốn mua: '))
    rank_ticket = int(input('Nhập hạng vé muốn mua(1-economy,2-Business):'))
    if rank_ticket == 1:
        rank_print = 'Economy'
    elif rank_ticket == 2:
        rank_print = 'Business'
    check_sit(amount_ticket)
    print('-- xác nhận đặt vé -- ')
    print(f'Số lượng:{amount_ticket} | Hạng:{rank_print}')
    caculate_ticket(amount_ticket,rank_ticket)
    print(f'Đặt vé thành công! ghế trống còn lại:{available_seats - amount_ticket}')
def minus_ticket(amount):
    global base_price
    global flight_revenue
    price_bring_back = (base_price * 0.8)*amount
    flight_revenue -= price_bring_back
    print(f'Hủy vé thành công.hệ thống đã hoàn lại:{price_bring_back}(80% giá cơ bản)')
    return flight_revenue
def check_seat(amount):
    global available_seats
    if amount + available_seats > 50:
        print('Lỗi,số ghế ngồi lớn hơn 50,không thể thực hiện hoàn tiền')
        return main()
    
def cancel_ticket():
    amount_cancel_ticket = int(input('Nhập số lượng vé muốn hoàn: '))
    check_seat(amount_cancel_ticket)
    minus_ticket(amount_cancel_ticket)
def display_flight():
    print(f"""
          --Tình trạng chuyển bay 2026--
          sức chứa tối đa: 50
          ghế đã đặt : {50 - available_seats}
          ghế trống: {flight_revenue}
          Tổng doanh thu hiện tại: {flight_revenue}
          """)
def main():
    while True:
        print('============= SKYBOOKING SYSTEM =============')
        print('Chuyến bay: VN2026 | Khởi hành: Hà Nội')
        print('1. Đặt vé máy bay')
        print('2. Hủy vé & Hoàn tiền')
        print('3. Xem tình trạng chuyến bay')
        print('4. Đóng hệ thống')
        print('=============================================')
        choose = input('Nhập lựa chọn của bạn: ')
        match choose:
            case '1':
                buy_ticket()
            case '2':
                cancel_ticket
            case '3':
                display_flight()
            case '4':
                break
main()