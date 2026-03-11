# 🏨 HotelWave
### A File-Based Hotel Management Information System built with Python

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Database](https://img.shields.io/badge/Database-Text%20Files-green?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=flat-square)

---

## 📖 About

HotelWave is a terminal-based **Hotel Management Information System (MIS)** built entirely in Python using the standard library — no external dependencies required. It simulates the core operations of a hotel through a file-based architecture, where all data is stored and managed using plain `.txt` files.

The system is designed around two portals:
- **Guest Portal** — for guests to book rooms, request services, make payments, and give feedback
- **Staff Portal** — for hotel staff with role-based access control across four roles

What makes HotelWave practical is its simplicity. There is no database server to set up, no framework to install — just Python and a folder of text files. It demonstrates how a fully functional MIS can be built using only core programming concepts: file I/O, functions, loops, and conditional logic.

---

## ✨ Features

- 🔐 **Role-Based Access Control** — Four staff roles with different permissions (Admin, Manager, Receptionist, Housekeeping)
- 🛏️ **Room Management** — Track room availability in real time (AVAILABLE / OCCUPIED / MAINTENANCE)
- 📅 **Smart Booking** — Auto-calculates total bill based on room price × number of nights
- 🔄 **Auto Room Status** — Room flips OCCUPIED on booking and back to AVAILABLE on checkout
- 🛎️ **Service Requests** — Guests can request hotel services; staff can track and update status
- 💳 **Payment Tracking** — Supports UPI, Credit Card, Debit Card, and Cash
- ⭐ **Feedback System** — Guests can rate their stay (1–5 stars) with comments
- 📁 **File-Based Database** — All data persisted in 9 plain `.txt` files
- 🚀 **Zero Setup** — Runs out of the box with just Python 3

---

## 🗂️ Project Structure

```
hotelwave/
│
├── Hotel_Wave.py            # Main application
├── README.md                # This file
│
└── dataset/                 # Sample data files
    ├── rooms.txt
    ├── guests.txt
    ├── bookings.txt
    ├── services.txt
    ├── service_requests.txt
    ├── payments.txt
    ├── feedback.txt
    ├── permissions.txt
    └── staff.txt
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed on your machine

### Installation & Run

```bash
# 1. Clone the repository
git clone https://github.com/your-username/hotelwave.git

# 2. Navigate into the folder
cd hotelwave

# 3. Copy the sample dataset files to root
cp dataset/*.txt .

# 4. Run the application
python3 Hotel_Wave.py
```

> On first run, a default Admin account is automatically created.
> Log in to the **Staff Portal** with Employee ID: `10001`

---

## 🗃️ Database Schema

| File | Entity | Key Fields |
|------|--------|-----------|
| `rooms.txt` | Room | room_id, room_type, price, floor, status |
| `guests.txt` | Guest | guest_id, name, phone, email, id_proof |
| `bookings.txt` | Booking | booking_id, guest_id, room_id, check_in, check_out, total, status |
| `services.txt` | Service | service_id, service_name, price, availability |
| `service_requests.txt` | Service Request | request_id, guest_id, service_id, emp_id, status |
| `payments.txt` | Payment | payment_id, booking_id, guest_id, amount, method, status |
| `feedback.txt` | Feedback | feedback_id, guest_id, rating, comment |
| `permissions.txt` | Permission | role_id, password, description |
| `staff.txt` | Staff | emp_id, name, phone, email, department, status, role_id |

---

## 👥 Role-Based Access

| Role ID | Role | Access Level |
|---------|------|-------------|
| R01 | Admin 👑 | Full access — all 21 operations across every module |
| R02 | Manager 📊 | View all data + manage checkouts |
| R03 | Receptionist 🏩 | Add guests, manage bookings and payments |
| R04 | Housekeeping 🧹 | Update room status and service requests |

---

## 🧩 Modules

| # | Module | Operations |
|---|--------|-----------|
| 1 | Rooms | Add, Display All, Display Available, Update Status |
| 2 | Guests | Add, Display, View Profile, Update, Delete |
| 3 | Bookings | Book (with auto bill), Display, Checkout |
| 4 | Services | Add, Display |
| 5 | Service Requests | Raise, Display, Update Status |
| 6 | Payments | Add, Display |
| 7 | Feedback | Add with star rating, Display |
| 8 | Permissions | Display roles |
| 9 | Staff | Add, Display, Update |

---

## 🔄 How It Works

```
run program
    │
    ├──▶ Guest Portal
    │       ├── Enter Guest ID
    │       ├── View Profile / Available Rooms
    │       ├── Book a Room  ──▶ Auto Bill Calculated
    │       ├── Request Service
    │       ├── Make Payment
    │       └── Give Feedback
    │
    └──▶ Staff Portal
            ├── Enter Employee ID
            ├── Role Check
            ├── R01 Admin       ──▶ Full CRUD on all modules
            ├── R02 Manager     ──▶ View all + checkout
            ├── R03 Receptionist──▶ Guests, bookings, payments
            └── R04 Housekeeping──▶ Rooms, service requests
```

---

## 📊 Sample Data

The `dataset/` folder includes pre-loaded sample data:
- **6 rooms** across 3 floors (Single, Double, Suite)
- **4 guests** with different ID proof types
- **3 bookings** (2 confirmed, 1 checked out)
- **5 services** (Spa, Laundry, Room Service, Airport Transfer, Swimming Pool)
- **4 staff members** across all roles
- **3 payments** and **2 feedback** entries

---

## 🛠️ Built With

- **Language** — Python 3.x (standard library only)
- **Storage** — Plain text files (.txt), comma-separated
- **Modules used** — `random`, `datetime`

---

## 📄 License

This project is licensed under the MIT License.

---

> *HotelWave — Simplifying hotel operations, one text file at a time.*
