import random
from datetime import datetime

# ============================================================
#   HotelWave 🏨 - Hotel Management System
#   File-based CRM for Hotels
# ============================================================


# ─────────────────────────────────────────────
#  FILE INITIALIZATION
# ─────────────────────────────────────────────

def init_files():
    """Create all data files if they don't exist, and seed default data on first run."""
    for filename in ['rooms.txt', 'guests.txt', 'bookings.txt',
                     'services.txt', 'service_requests.txt',
                     'payments.txt', 'feedback.txt']:
        open(filename, 'a').close()

    # Write default permissions only if file is empty
    with open('permissions.txt', 'a+') as f:
        f.seek(0)
        if not f.read():
            f.write("R01,1234,Admin: Full access to all features and settings\n")
            f.write("R02,2345,Manager: View all data, manage bookings and payments\n")
            f.write("R03,3456,Receptionist: Manage guests, bookings, and payments\n")
            f.write("R04,4567,Housekeeping: View and update room and service request status\n")

    # Seed a default Admin staff on first run if staff file is empty
    with open('staff.txt', 'a+') as f:
        f.seek(0)
        if not f.read():
                  f.write("10001,Admin,9999999999,admin@hotel.com,MANAGEMENT,ACTIVE,R01\n")
        print("="*44)
        print("  First-time setup complete!")
        print("  Default Admin account created.")
        print("  Staff Portal login -> Employee ID: 10001")
        print("="*44)
        print()


# ─────────────────────────────────────────────
#  4.1  ROOM
# ─────────────────────────────────────────────

def add_room():
    room_id = input("Enter Room ID: ")
    room_type = input("Enter Room Type (SINGLE/DOUBLE/SUITE): ").upper()
    price = input("Enter Price per Night: ")
    floor = input("Enter Floor Number: ")
    status = "AVAILABLE"
    with open('rooms.txt', 'a') as f:
        f.write(f"{room_id},{room_type},{price},{floor},{status}\n")
    print("Room Added Successfully ✅")


def display_rooms():
    print("ROOMS 🏨\n" + "-"*30)
    with open('rooms.txt', 'r') as f:
        content = f.read()
        print(content if content.strip() else "No rooms found.")
    print()


def display_available_rooms():
    print("AVAILABLE ROOMS ✅\n" + "-"*30)
    found = False
    with open('rooms.txt', 'r') as f:
        for line in f:
            d = line.strip().split(',')
            if len(d) >= 5 and d[4] == 'AVAILABLE':
                print(f"Room ID: {d[0]} | Type: {d[1]} | Price/Night: Rs.{d[2]} | Floor: {d[3]}")
                found = True
    if not found:
        print("No rooms available currently.")
    print()


def update_room_status(room_id, new_status):
    found = False
    with open('rooms.txt', 'r+') as f:
        lines = f.readlines()
        f.seek(0)
        for i, line in enumerate(lines):
            if line.startswith(room_id + ','):
                found = True
                d = line.strip().split(',')
                lines[i] = f"{d[0]},{d[1]},{d[2]},{d[3]},{new_status}\n"
                break
        f.writelines(lines)
        f.truncate()
    if found:
        print(f"Room {room_id} status updated to {new_status}")
    else:
        print("Room not found!")


# ─────────────────────────────────────────────
#  4.2  GUEST
# ─────────────────────────────────────────────

def add_guest():
    guest_id = input("Enter Guest ID: ")
    name = input("Enter Guest Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")
    id_proof = input("Enter ID Proof Type (AADHAR/PASSPORT/DRIVING LICENSE): ").upper()
    with open('guests.txt', 'a') as f:
        f.write(f"{guest_id},{name},{phone},{email},{id_proof}\n")
    print("Guest Registered Successfully ✅")


def display_guests():
    print("GUESTS 👤\n" + "-"*30)
    with open('guests.txt', 'r') as f:
        content = f.read()
        print(content if content.strip() else "No guests found.")
    print()


def view_guest_profile(guest_id):
    print("Your Profile 😎\n" + "-"*30)
    found = False
    with open('guests.txt', 'r') as f:
        for line in f:
            if line.startswith(guest_id + ','):
                d = line.strip().split(',')
                print(f"ID       : {d[0]}")
                print(f"Name     : {d[1]}")
                print(f"Phone    : {d[2]}")
                print(f"Email    : {d[3]}")
                print(f"ID Proof : {d[4]}")
                found = True
                break
    if not found:
        print("Guest not found!")
    print()


def update_guest():
    guest_id = input("Enter Guest ID to update: ")
    found = False
    with open('guests.txt', 'r+') as f:
        lines = f.readlines()
        f.seek(0)
        for i, line in enumerate(lines):
            if line.startswith(guest_id + ','):
                found = True
                existing = line.strip().split(',')
                name    = input(f"New name    [{existing[1]}]: ") or existing[1]
                phone   = input(f"New phone   [{existing[2]}]: ") or existing[2]
                email   = input(f"New email   [{existing[3]}]: ") or existing[3]
                idproof = input(f"New ID proof[{existing[4]}]: ") or existing[4]
                lines[i] = f"{guest_id},{name},{phone},{email},{idproof}\n"
                break
        if not found:
            print("Guest not found!")
            return
        f.writelines(lines)
        f.truncate()
    print("Guest updated successfully!")


def delete_guest():
    guest_id = input("Enter Guest ID to delete: ")
    found = False
    with open('guests.txt', 'r+') as f:
        lines = f.readlines()
        f.seek(0)
        for line in lines:
            if not line.startswith(guest_id + ','):
                f.write(line)
            else:
                found = True
        f.truncate()
    print("Guest deleted successfully!" if found else "Guest not found!")


# ─────────────────────────────────────────────
#  4.3  BOOKING
# ─────────────────────────────────────────────

def add_booking(guest_id):
    booking_id = random.randint(1000, 9999)

    display_available_rooms()
    room_id = input("Enter Room ID to book: ")

    room_available = False
    room_price = 0
    with open('rooms.txt', 'r') as f:
        for line in f:
            d = line.strip().split(',')
            if d[0] == room_id and d[4] == 'AVAILABLE':
                room_available = True
                room_price = int(d[2])
                break

    if not room_available:
        print("Sorry, this room is not available!")
        return

    check_in  = input("Enter Check-in Date  (DD/MM/YYYY): ")
    check_out = input("Enter Check-out Date (DD/MM/YYYY): ")

    try:
        ci = datetime.strptime(check_in,  "%d/%m/%Y")
        co = datetime.strptime(check_out, "%d/%m/%Y")
        nights = (co - ci).days
        if nights <= 0:
            print("Check-out must be after check-in!")
            return
        total = nights * room_price
    except ValueError:
        print("Invalid date format! Use DD/MM/YYYY")
        return

    with open('bookings.txt', 'a') as f:
        f.write(f"{booking_id},{guest_id},{room_id},{check_in},{check_out},{total},CONFIRMED\n")

    update_room_status(room_id, 'OCCUPIED')

    print(f"\nBooking Confirmed! 🎉")
    print(f"Booking ID  : {booking_id}")
    print(f"Room        : {room_id}")
    print(f"Check-in    : {check_in}")
    print(f"Check-out   : {check_out}")
    print(f"Nights      : {nights}")
    print(f"Total Bill  : Rs.{total}")


def display_bookings():
    print("BOOKINGS 📋\n" + "-"*30)
    with open('bookings.txt', 'r') as f:
        content = f.read()
        print(content if content.strip() else "No bookings found.")
    print()


def checkout_booking():
    booking_id = input("Enter Booking ID to checkout: ")
    found = False
    room_to_free = None
    with open('bookings.txt', 'r+') as f:
        lines = f.readlines()
        f.seek(0)
        for i, line in enumerate(lines):
            if line.startswith(booking_id + ','):
                found = True
                d = line.strip().split(',')
                room_to_free = d[2]
                lines[i] = f"{d[0]},{d[1]},{d[2]},{d[3]},{d[4]},{d[5]},CHECKED OUT\n"
                break
        if not found:
            print("Booking not found!")
            return
        f.writelines(lines)
        f.truncate()
    update_room_status(room_to_free, 'AVAILABLE')
    print("Checkout successful! Room is now available 👋")


# ─────────────────────────────────────────────
#  4.4  SERVICES
# ─────────────────────────────────────────────

def add_service():
    service_id   = input("Enter Service ID: ")
    service_name = input("Enter Service Name: ")
    price        = input("Enter Price: ")
    availability = input("Enter Availability (AVAILABLE/UNAVAILABLE): ").upper()
    with open('services.txt', 'a') as f:
        f.write(f"{service_id},{service_name},{price},{availability}\n")
    print("Service Added Successfully ✅")


def display_services():
    print("SERVICES WE OFFER 🛎️\n" + "-"*30)
    with open('services.txt', 'r') as f:
        content = f.read()
        print(content if content.strip() else "No services found.")
    print()


# ─────────────────────────────────────────────
#  4.5  SERVICE REQUESTS
# ─────────────────────────────────────────────

def raise_service_request(guest_id):
    display_services()
    service_id = input("Enter Service ID you need: ")

    found = False
    with open('services.txt', 'r') as f:
        for line in f:
            d = line.strip().split(',')
            if d[0] == service_id and d[3] == 'AVAILABLE':
                found = True
                break

    if not found:
        print("Service not found or currently unavailable!")
        return

    request_id = random.randint(100, 999)
    emp_id     = random.randint(10, 50)

    with open('service_requests.txt', 'a') as f:
        f.write(f"{request_id},{guest_id},{service_id},{emp_id},PENDING\n")

    print(f"\nService Request Raised! ✅")
    print(f"Request ID : {request_id}")
    print("Our staff will attend to you shortly.")


def display_service_requests():
    print("SERVICE REQUESTS 🔧\n" + "-"*30)
    with open('service_requests.txt', 'r') as f:
        content = f.read()
        print(content if content.strip() else "No service requests found.")
    print()


def update_service_request():
    request_id = input("Enter Request ID to update: ")
    found = False
    with open('service_requests.txt', 'r+') as f:
        lines = f.readlines()
        f.seek(0)
        for i, line in enumerate(lines):
            if line.startswith(request_id + ','):
                found = True
                d = line.strip().split(',')
                new_status = input(f"New status [Currently: {d[4]}] (PENDING/IN PROGRESS/DONE): ").upper()
                lines[i] = f"{d[0]},{d[1]},{d[2]},{d[3]},{new_status}\n"
                break
        if not found:
            print("Request not found!")
            return
        f.writelines(lines)
        f.truncate()
    print("Service request updated successfully!")


# ─────────────────────────────────────────────
#  4.6  PAYMENT
# ─────────────────────────────────────────────

def add_payment(guest_id):
    print("Your Bookings:\n" + "-"*30)
    with open('bookings.txt', 'r') as f:
        for line in f:
            d = line.strip().split(',')
            if len(d) >= 7 and d[1] == guest_id:
                print(f"Booking ID: {d[0]} | Room: {d[2]} | Total: Rs.{d[5]} | Status: {d[6]}")

    booking_id = input("\nEnter Booking ID to pay for: ")

    amount = None
    with open('bookings.txt', 'r') as f:
        for line in f:
            d = line.strip().split(',')
            if d[0] == booking_id:
                amount = d[5]
                break

    if amount is None:
        print("Booking not found!")
        return

    print(f"Amount Due: Rs.{amount}")
    pmt_method = input("Enter Payment Method (UPI/CREDIT CARD/DEBIT CARD/CASH): ").upper()
    pmt_id     = random.randint(100000, 999999)

    with open('payments.txt', 'a') as f:
        f.write(f"{pmt_id},{booking_id},{guest_id},{amount},{pmt_method},SUCCESS\n")

    print(f"\nPayment Successful! 💳")
    print(f"Payment ID  : {pmt_id}")
    print(f"Amount Paid : Rs.{amount}")
    print(f"Method      : {pmt_method}")


def display_payments():
    print("PAYMENTS 💰\n" + "-"*30)
    with open('payments.txt', 'r') as f:
        content = f.read()
        print(content if content.strip() else "No payments found.")
    print()


# ─────────────────────────────────────────────
#  4.7  FEEDBACK
# ─────────────────────────────────────────────

def add_feedback(guest_id):
    feedback_id = random.randint(1000, 9999)
    print("\nRate your stay:")
    print("1 - Poor | 2 - Fair | 3 - Good | 4 - Very Good | 5 - Excellent")
    rating = input("Enter Rating (1-5): ")

    if rating not in ['1', '2', '3', '4', '5']:
        print("Invalid rating!")
        return

    comment = input("Enter your comment: ")

    with open('feedback.txt', 'a') as f:
        f.write(f"{feedback_id},{guest_id},{rating},{comment}\n")
    print("\nThank you for your feedback! 🙏")


def display_feedback():
    print("GUEST FEEDBACK ⭐\n" + "-"*30)
    found = False
    with open('feedback.txt', 'r') as f:
        for line in f:
            d = line.strip().split(',')
            if len(d) >= 4:
                stars = '*' * int(d[2])
                print(f"[{d[0]}] Guest {d[1]}: {stars} ({d[2]}/5) - {d[3]}")
                found = True
    if not found:
        print("No feedback yet.")
    print()


# ─────────────────────────────────────────────
#  4.8  ROLES & PERMISSIONS
# ─────────────────────────────────────────────

def display_permissions():
    print("ROLES & PERMISSIONS 🔐\n" + "-"*30)
    with open('permissions.txt', 'r') as f:
        print(f.read())


# ─────────────────────────────────────────────
#  4.9  STAFF
# ─────────────────────────────────────────────

def add_staff():
    emp_id     = random.randint(10000, 99999)
    name       = input("Enter Staff Name: ")
    phone      = input("Enter Phone Number: ")
    email      = input("Enter Email: ")
    department = input("Enter Department (FRONT DESK/HOUSEKEEPING/MANAGEMENT/KITCHEN): ").upper()
    display_permissions()
    role_id    = input("Enter Role ID: ")

    with open('staff.txt', 'a') as f:
        f.write(f"{emp_id},{name},{phone},{email},{department},ACTIVE,{role_id}\n")
    print(f"\nStaff Added Successfully! Employee ID: {emp_id}")


def display_staff():
    print("STAFF 👨‍💼\n" + "-"*30)
    with open('staff.txt', 'r') as f:
        content = f.read()
        print(content if content.strip() else "No staff found.")
    print()


def update_staff():
    emp_id = input("Enter Employee ID to update: ")
    found  = False
    with open('staff.txt', 'r+') as f:
        lines = f.readlines()
        f.seek(0)
        for i, line in enumerate(lines):
            if line.startswith(emp_id + ','):
                found = True
                d = line.strip().split(',')
                emp_status = input(f"New status [Currently: {d[5]}] (ACTIVE/INACTIVE): ").upper()
                display_permissions()
                role_id = input(f"New role ID [Currently: {d[6]}]: ") or d[6]
                lines[i] = f"{d[0]},{d[1]},{d[2]},{d[3]},{d[4]},{emp_status},{role_id}\n"
                break
        if not found:
            print("Staff not found!")
            return
        f.writelines(lines)
        f.truncate()
    print("Staff updated successfully!")


# ─────────────────────────────────────────────
#  5.1  GUEST MENU
# ─────────────────────────────────────────────

def guest_menu():
    print("\nWelcome to HotelWave 🏨")
    guest_id = input("Please enter your Guest ID: ")

    found = False
    guest_name = ""
    with open('guests.txt', 'r') as f:
        for line in f:
            if line.startswith(guest_id + ','):
                found = True
                guest_name = line.strip().split(',')[1]
                break

    if not found:
        print("Guest not found! Please register at the front desk.")
        return

    print(f"\nHey {guest_name}, welcome back! 😊")
    print("\nWhat would you like to do?")
    print("-" * 35)
    print("1.  View my profile")
    print("2.  View available rooms")
    print("3.  Book a room")
    print("4.  View all services")
    print("5.  Request a service")
    print("6.  Make payment")
    print("7.  Give feedback")

    go_on = "yes"
    while go_on == "yes":
        try:
            choice = int(input("\nEnter your choice: "))
        except ValueError:
            print("Please enter a number.")
            continue
        print()
        if   choice == 1: view_guest_profile(guest_id)
        elif choice == 2: display_available_rooms()
        elif choice == 3: add_booking(guest_id)
        elif choice == 4: display_services()
        elif choice == 5: raise_service_request(guest_id)
        elif choice == 6: add_payment(guest_id)
        elif choice == 7: add_feedback(guest_id)
        else: print("Invalid choice 🚫")
        go_on = input("Continue with the menu? (yes/no): ").strip().lower()


# ─────────────────────────────────────────────
#  5.2  COMPANY MENU
# ─────────────────────────────────────────────

def company_menu():
    print("\nWelcome to HotelWave 🏨 - Staff Portal")
    emp_id = input("Please enter your Employee ID: ")

    found      = False
    emp_details = []
    with open('staff.txt', 'r') as f:
        for line in f:
            if line.startswith(emp_id + ','):
                found = True
                emp_details = line.strip().split(',')
                break

    if not found:
        print("Employee not found!")
        return

    print(f"\nHey {emp_details[1]}, hope you're doing well 😉\n")
    role = emp_details[6].strip()

    # ── ADMIN ──────────────────────────────────────────────
    if role == 'R01':
        print("Role: Admin 👑")
        print("\nGuest Functions:")
        print("  1.  Add Guest          2.  Display Guests")
        print("  3.  Update Guest       4.  Delete Guest")
        print("\nRoom Functions:")
        print("  5.  Add Room           6.  Display Rooms")
        print("  7.  Available Rooms")
        print("\nBooking Functions:")
        print("  8.  Make Booking       9.  Display Bookings")
        print("  10. Checkout")
        print("\nService Functions:")
        print("  11. Add Service        12. Display Services")
        print("  13. Service Requests   14. Update Service Request")
        print("\nPayment Functions:")
        print("  15. Add Payment        16. Display Payments")
        print("\nStaff Functions:")
        print("  17. Add Staff          18. Display Staff")
        print("  19. Update Staff")
        print("\nOther:")
        print("  20. Display Feedback   21. Display All Files")

        go_on = "yes"
        while go_on == "yes":
            try:
                choice = int(input("\nEnter your choice: "))
            except ValueError:
                print("Please enter a number.")
                continue
            print()
            if   choice == 1:  add_guest()
            elif choice == 2:  display_guests()
            elif choice == 3:  update_guest()
            elif choice == 4:  delete_guest()
            elif choice == 5:  add_room()
            elif choice == 6:  display_rooms()
            elif choice == 7:  display_available_rooms()
            elif choice == 8:
                gid = input("Enter Guest ID: ")
                add_booking(gid)
            elif choice == 9:  display_bookings()
            elif choice == 10: checkout_booking()
            elif choice == 11: add_service()
            elif choice == 12: display_services()
            elif choice == 13: display_service_requests()
            elif choice == 14: update_service_request()
            elif choice == 15:
                gid = input("Enter Guest ID: ")
                add_payment(gid)
            elif choice == 16: display_payments()
            elif choice == 17: add_staff()
            elif choice == 18: display_staff()
            elif choice == 19: update_staff()
            elif choice == 20: display_feedback()
            elif choice == 21:
                display_guests(); display_rooms(); display_bookings()
                display_services(); display_service_requests()
                display_payments(); display_staff(); display_feedback()
            else: print("Invalid choice 🚫")
            go_on = input("Continue with the menu? (yes/no): ").strip().lower()

    # ── MANAGER ────────────────────────────────────────────
    elif role == 'R02':
        print("Role: Manager 📊")
        print("  1. Display Guests    2. Display Rooms")
        print("  3. Display Bookings  4. Display Payments")
        print("  5. Display Staff     6. Display Feedback")
        print("  7. Checkout Guest")

        go_on = "yes"
        while go_on == "yes":
            try:
                choice = int(input("\nEnter your choice: "))
            except ValueError:
                print("Please enter a number.")
                continue
            print()
            if   choice == 1: display_guests()
            elif choice == 2: display_rooms()
            elif choice == 3: display_bookings()
            elif choice == 4: display_payments()
            elif choice == 5: display_staff()
            elif choice == 6: display_feedback()
            elif choice == 7: checkout_booking()
            else: print("Invalid choice 🚫")
            go_on = input("Continue with the menu? (yes/no): ").strip().lower()

    # ── RECEPTIONIST ───────────────────────────────────────
    elif role == 'R03':
        print("Role: Receptionist 🏩")
        print("  1. Add Guest          2. Display Guests")
        print("  3. Available Rooms    4. Make Booking")
        print("  5. Add Payment        6. Display Payments")
        print("  7. Checkout Guest")

        go_on = "yes"
        while go_on == "yes":
            try:
                choice = int(input("\nEnter your choice: "))
            except ValueError:
                print("Please enter a number.")
                continue
            print()
            if   choice == 1: add_guest()
            elif choice == 2: display_guests()
            elif choice == 3: display_available_rooms()
            elif choice == 4:
                gid = input("Enter Guest ID: ")
                add_booking(gid)
            elif choice == 5:
                gid = input("Enter Guest ID: ")
                add_payment(gid)
            elif choice == 6: display_payments()
            elif choice == 7: checkout_booking()
            else: print("Invalid choice 🚫")
            go_on = input("Continue with the menu? (yes/no): ").strip().lower()

    # ── HOUSEKEEPING ───────────────────────────────────────
    elif role == 'R04':
        print("Role: Housekeeping 🧹")
        print("  1. Display Rooms          2. Update Room Status")
        print("  3. Display Service Requests  4. Update Service Request")

        go_on = "yes"
        while go_on == "yes":
            try:
                choice = int(input("\nEnter your choice: "))
            except ValueError:
                print("Please enter a number.")
                continue
            print()
            if   choice == 1: display_rooms()
            elif choice == 2:
                rid    = input("Enter Room ID: ")
                status = input("New status (AVAILABLE/OCCUPIED/MAINTENANCE): ").upper()
                update_room_status(rid, status)
            elif choice == 3: display_service_requests()
            elif choice == 4: update_service_request()
            else: print("Invalid choice 🚫")
            go_on = input("Continue with the menu? (yes/no): ").strip().lower()

    else:
        print("Unknown role. Access denied!")


# ─────────────────────────────────────────────
#  5.3  MASTER MENU
# ─────────────────────────────────────────────

def run_hotelwave():
    init_files()
    print("\n" + "="*44)
    print("        Welcome to HotelWave 🏨          ")
    print("="*44)
    print("\nEnter 1  for Staff / Company Portal")
    print("Enter 2  for Guest Portal")
    print("Enter 0  to Exit")

    try:
        n = int(input("\nEnter your choice: "))
    except ValueError:
        print("Invalid entry 🚫")
        return

    print()
    if   n == 1: company_menu()
    elif n == 2: guest_menu()
    elif n == 0: print("Thank you for using HotelWave! Goodbye 👋")
    else:        print("Invalid entry 🚫")


# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────

if __name__ == "__main__":
    run_hotelwave()
