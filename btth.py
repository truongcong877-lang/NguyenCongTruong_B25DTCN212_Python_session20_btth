import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]


def display_tickets(tickets: list):
    print("\n--- DANH SÁCH VÉ ---")
    print(f"{'Mã Vé':<6} | {'Tên Khách Hàng':<15} | {'Giá Vé':<7} | {'Chỗ Ngồi':<8} | Trạng Thái")
    print("-" * 65)
    
    if not tickets:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    for ticket in tickets:
        try:
            t_id = ticket["ticket_id"]
            name = ticket["buyer_name"]
            price = ticket["price"]
            status = ticket["status"]
            seat_tuple = ticket["seat"]
            
            seat_str = f"{seat_tuple[0]}-{seat_tuple[1]}"
            status_display = f"Cancelled [ĐÃ HỦY]" if status == "Cancelled" else status
            
            print(f"{t_id:<6} | {name:<15} | {price:<7.1f} | {seat_str:<8} | {status_display}")
            
        except KeyError as e:
            print(f"Lỗi: Một vé đang bị thiếu dữ liệu, vui lòng kiểm tra lại.")
            logging.error(f"Missing key while displaying ticket: {e}")
            print("-" * 65)
            return

    print("-" * 65)
    logging.info("User viewed ticket list.")


def book_ticket(tickets: list):
    print("\n--- ĐẶT VÉ MỚI ---")
    
    while True:
        ticket_id = input("Nhập mã vé: ").strip()
        if any(t["ticket_id"] == ticket_id for t in tickets):
            print(f"Lỗi: Mã vé {ticket_id} đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            continue
        break

    buyer_name = input("Nhập tên khách hàng: ").strip()

    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                print("Giá vé phải lớn hơn 0. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("Giá vé phải là số. Vui lòng nhập lại.")
            logging.warning("Invalid price input while booking ticket")

    area = input("Nhập khu vực ghế: ").strip().upper()
    while True:
        try:
            seat_num = int(input("Nhập số ghế: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    new_ticket = {
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (area, seat_num)
    }
    
    tickets.append(new_ticket)
    print(f"\nThành công: Đã đặt vé {ticket_id} cho khách hàng {buyer_name}.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets: list):
    print("\n--- ĐỔI CHỖ NGỒI ---")
    ticket_id = input("Nhập mã vé cần đổi chỗ: ").strip()
    
    found_ticket = None
    for t in tickets:
        if t["ticket_id"] == ticket_id:
            found_ticket = t
            break
            
    if not found_ticket:
        print(f"Không tìm thấy vé mang mã {ticket_id}.")
        logging.warning(f"Change seat failed - Ticket {ticket_id} not found")
        return

    new_area = input("Nhập khu vực ghế mới: ").strip().upper()
    while True:
        try:
            new_seat_num = int(input("Nhập số ghế mới: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên. Vui lòng nhập lại.")

    found_ticket["seat"] = (new_area, new_seat_num)
    
    print(f"\nThành công: Đã đổi chỗ vé {ticket_id} sang {new_area}-{new_seat_num}.")
    logging.info(f"Seat changed for ticket {ticket_id} to {new_area}-{new_seat_num}")


def cancel_ticket(tickets: list):
    print("\n--- HỦY VÉ ---")
    ticket_id = input("Nhập mã vé cần hủy: ").strip()

    for t in tickets:
        if t["ticket_id"] == ticket_id:
            if t["status"] == "Cancelled":
                print(f"Vé {ticket_id} đã ở trạng thái Cancelled trước đó.")
                return
            
            t["status"] = "Cancelled"
            print(f"\nThành công: Vé {ticket_id} đã được hủy.")
            logging.warning(f"Ticket {ticket_id} has been cancelled.")
            return

    print(f"Không tìm thấy vé mang mã {ticket_id}.")
    logging.warning(f"Cancel ticket failed - Ticket {ticket_id} not found")


def calculate_total_revenue(ticket_list: list) -> float:
    total = 0.0
    for ticket in ticket_list:
        if ticket.get("status") == "Booked":
            total += ticket["price"]
    return total


def calculate_revenue(tickets: list):
    print("\n--- BÁO CÁO DOANH THU ---")
    
    total_booked = sum(1 for t in tickets if t.get("status") == "Booked")
    total_cancelled = sum(1 for t in tickets if t.get("status") == "Cancelled")
    
    try:
        valid_revenue = calculate_total_revenue(tickets)
        print(f"Tổng số vé đã đặt: {total_booked}")
        print(f"Tổng số vé đã hủy: {total_cancelled}")
        print(f"Tổng doanh thu hợp lệ: {valid_revenue:,}")
        logging.info(f"Revenue report generated. Total: {valid_revenue}")
        
    except KeyError as e:
        print("Lỗi: Một vé đang bị thiếu dữ liệu doanh thu.")
        print("Tổng doanh thu hợp lệ: 0.0")
        logging.error(f"Missing key while calculating revenue: {e}")