# AirTech Airport Management System — Complete Project Report

---

## Project Title

**AirTech Airport Management System**
*Developed by: Rudraksh Yadav*
*github : https://github.com/cyberuv/airtech*

---

## 1. Project Overview

The AirTech Airport Management System is a full-featured web-based application designed to manage and coordinate all major activities of an airport from a single centralized platform. The system enables airport staff to handle flight scheduling, passenger check-in and boarding, baggage tracking, crew and staff management, and real-time monitoring through a control office dashboard.

The primary goal of this system is to replace manual, paper-based airport operations with a fast, organized, and user-friendly digital solution that keeps all departments connected and data synchronized automatically at every step.

---

## 2. Objectives

- Store and manage passenger data including ticket numbers, flight assignments, check-in status, and baggage information.
- Manage flight details such as flight number, origin, destination, departure/arrival time, gate, and status.
- Handle crew, pilot, and airport staff records along with shift timings and flight assignments.
- Coordinate the full passenger journey: Booking → Check-in → Boarding → Departure → Arrival → Baggage → Exit.
- Track baggage from check-in counter to final collection.
- Provide a central control office dashboard for airport management to monitor all operations in real time.

---

## 3. Tech Stack

| Layer              | Technology                          |
|--------------------|--------------------------------------|
| Programming Language | Python 3.11                        |
| Backend Framework  | Flask (Python)                       |
| Frontend           | HTML5, CSS3, JavaScript (Vanilla)    |
| Templating Engine  | Jinja2 (via Flask)                   |
| Database           | Local File System (JSON files)       |
| Fonts              | Google Fonts — Inter                 |
| Project Folder     | `airtechbyR`                         |
| Server Port        | 5000                                 |

---

## 4. System Architecture

```
airtechbyR/
│
├── app.py                    ← Main Flask application (routes, logic)
│
├── data/                     ← Local file system database (JSON)
│   ├── flights.json          ← All flight records
│   ├── passengers.json       ← All passenger records
│   ├── staff.json            ← All staff/crew/pilot records
│   └── baggage.json          ← All baggage tracking records
│
├── templates/                ← Jinja2 HTML templates
│   ├── base.html             ← Shared layout (sidebar, header, flash messages)
│   ├── dashboard.html        ← Control Office Dashboard
│   ├── flights.html          ← Flight list and management
│   ├── flight_form.html      ← Add/Edit flight form
│   ├── passengers.html       ← Passenger list and management
│   ├── passenger_form.html   ← Add/Edit passenger form
│   ├── checkin.html          ← Check-in & Boarding coordination
│   ├── baggage.html          ← Baggage tracking
│   ├── staff.html            ← Crew & Staff list
│   └── staff_form.html       ← Add/Edit staff form
│
└── static/
    ├── css/style.css         ← Full custom CSS (dark theme, responsive)
    └── js/main.js            ← Live clock, search filter, flash auto-dismiss
```

---

## 5. Features & Modules

### 5.1 Control Office Dashboard

The main dashboard is the central command panel for airport management. It displays:

- **8 live statistics cards**: Total Flights, On Time, Delayed, Cancelled, Total Passengers, Checked In, Staff On Duty, Baggage In Transit.
- **Active Flights Table**: Shows flight number, route, departure time, gate, and real-time status.
- **Passenger Activity Table**: Shows all passengers with check-in and boarding status at a glance.
- **Staff On Duty Table**: Displays names, roles, shift times, and duty status.
- **Baggage Tracking Summary**: Tag numbers, status, and current location of all baggage.

---

### 5.2 Flight Management

Full Create, Read, Update, Delete (CRUD) operations for all flights.

**Fields per flight:**
- Flight Number
- Origin and Destination (with airport codes)
- Departure and Arrival Date & Time
- Gate Number
- Aircraft Type
- Passenger Capacity
- Status

**Status options (inline update from the table):**
- On Time
- Delayed
- Boarding
- Departed
- Arrived
- Cancelled

Staff can change flight status directly from a dropdown in the flights table — no page reload required.

---

### 5.3 Passenger Management

Full CRUD for passenger records with integrated journey workflow.

**Fields per passenger:**
- Full Name
- Ticket Number
- Assigned Flight
- Seat Number
- Passport Number
- Phone & Email
- Baggage Tag (auto-generated if baggage is added)

**Journey Stage Buttons (automated workflow):**

| Action | Button | Effect |
|--------|--------|--------|
| Check In | Green button | Sets check-in status; baggage moves to conveyor |
| Board | Blue button | Sets boarding status; baggage moved to aircraft hold |
| Arrive | Teal button | Sets arrival status; baggage sent to collection belt |

The system automatically updates baggage records every time a passenger advances through a stage.

**Passenger Journey Flow (visible in UI):**
```
Booking → Check-In → Boarding → Departure → Arrival → Baggage → Exit
```

---

### 5.4 Check-in & Boarding Coordination

A dedicated coordination page with a four-column board view:

| Column 1 | Column 2 | Column 3 | Column 4 |
|----------|----------|----------|----------|
| Not Yet Checked In | Checked In — Awaiting Boarding | Boarded — In Flight | Arrived |

Each passenger card shows name, ticket number, flight number, gate, and seat. Action buttons appear contextually based on the passenger's current stage.

A baggage status table at the bottom shows all baggage with current location and status codes.

---

### 5.5 Baggage Tracking System

Tracks every piece of baggage through its complete journey:

```
Check-In Counter → Conveyor Belt → Aircraft Hold → Arrival Belt → Collected
```

**Fields per baggage record:**
- Baggage Tag (unique auto-generated ID)
- Passenger Name (linked)
- Assigned Flight (linked)
- Weight
- Type (Checked / Carry-on)
- Status
- Current Location

Staff can update the status and location of any baggage item via a modal popup, or mark it as "Collected" with a single click.

---

### 5.6 Crew, Pilots & Staff Management

Complete staff directory with role-based filtering.

**Roles supported:**
- Pilot
- Co-Pilot
- Cabin Crew
- Ground Staff
- Security
- Management
- Technical

**Fields per staff member:**
- Full Name
- Employee ID
- Role
- License Number (for pilots/co-pilots)
- Assigned Flight
- Shift Start and End Time
- Status (On Duty / Off Duty / On Leave)
- Phone & Email

**Tab filters at the top of the page** allow filtering the table by role (All, Pilots, Co-Pilots, Cabin Crew, Ground Staff, Security).

---

## 6. Data Management (Local File System Database)

All data is stored in human-readable JSON files in the `data/` folder. The system handles all file operations automatically with built-in helper functions:

```python
load_data(filename)   # Read JSON file into Python list
save_data(filename, data)  # Write Python list back to JSON file
get_id()              # Generate a unique short ID for new records
```

**Seed Data:** The system automatically creates sample data on the first launch so the dashboard is never empty. This includes 4 sample flights, 3 passengers, 5 staff members, and 3 baggage records.

---

## 7. API Endpoint

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/` | GET | Control Dashboard |
| `/flights` | GET | List all flights |
| `/flights/add` | GET/POST | Add a new flight |
| `/flights/edit/<id>` | GET/POST | Edit a flight |
| `/flights/delete/<id>` | POST | Delete a flight |
| `/flights/status/<id>` | POST | Update flight status only |
| `/passengers` | GET | List all passengers |
| `/passengers/add` | GET/POST | Add a new passenger |
| `/passengers/edit/<id>` | GET/POST | Edit a passenger |
| `/passengers/delete/<id>` | POST | Delete a passenger |
| `/passengers/checkin/<id>` | POST | Check in a passenger |
| `/passengers/board/<id>` | POST | Board a passenger |
| `/passengers/arrive/<id>` | POST | Mark passenger as arrived |
| `/checkin` | GET | Check-in coordination board |
| `/baggage` | GET | List all baggage |
| `/baggage/update/<id>` | POST | Update baggage status/location |
| `/baggage/collect/<id>` | POST | Mark baggage as collected |
| `/staff` | GET | List all staff |
| `/staff/add` | GET/POST | Add a staff member |
| `/staff/edit/<id>` | GET/POST | Edit a staff member |
| `/staff/delete/<id>` | POST | Delete a staff member |
| `/api/stats` | GET | JSON summary of all statistics |

---

## 8. User Interface Design

The interface uses a dark theme designed for control room environments:

- **Sidebar navigation** with clear icons and active state highlighting
- **Live clock** in the top header bar (updates every second)
- **Color-coded status badges**: Green (On Time/Checked In), Orange (Delayed), Red (Cancelled), Blue (Boarded), Teal (Arrived)
- **Gate badges** displayed in indigo for quick visual reference
- **Role tags** for staff displayed in color-coded chips by role type
- **Flash messages** that appear on every action and auto-dismiss after 4 seconds
- **Search/filter** on every table for quick lookup
- **Responsive layout** that adjusts for different screen sizes
- **Modals** for baggage status updates without leaving the page

---

## 9. Full Workflow Cycle

The system follows the complete airport operational cycle:

```
1. FLIGHT ADDED          → Flight scheduled in system
2. STAFF ASSIGNED        → Pilot, co-pilot, crew assigned to flight
3. PASSENGER ADDED       → Booking recorded, baggage tag created
4. CHECK-IN              → Passenger status updated, baggage sent to conveyor
5. BOARDING              → Passenger boarded, baggage loaded to aircraft hold
6. DEPARTURE             → Flight status updated to Departed
7. ARRIVAL               → Passenger marked arrived, baggage sent to collection belt
8. BAGGAGE COLLECTED     → Bag marked Collected, journey complete
9. REPEAT                → Process repeats for every new flight
```

All steps are connected. When a passenger moves to a new stage, the baggage record updates automatically. The dashboard reflects all changes in real time.

---

## 10. Sample Data (Pre-loaded)

### Flights
| Flight | Route | Gate | Status |
|--------|-------|------|--------|
| AT-101 | Karachi → Lahore | A3 | On Time |
| AT-205 | Islamabad → Dubai | B7 | Delayed |
| AT-312 | Lahore → London | C2 | On Time |
| AT-450 | Dubai → Karachi | D1 | Cancelled |

### Staff
| Name | Role | Shift | Status |
|------|------|-------|--------|
| Capt. Tariq Mehmood | Pilot | 06:00–14:00 | On Duty |
| Capt. Nadia Hussain | Co-Pilot | 06:00–14:00 | On Duty |
| Bilal Akhtar | Cabin Crew | 07:00–15:00 | On Duty |
| Zara Malik | Ground Staff | 08:00–16:00 | On Duty |
| Hassan Raza | Security | 00:00–08:00 | Off Duty |

---

## 11. How to Run

1. Make sure Python 3.11 and Flask are installed.
2. source myenv/bin/activate
3. pip install flask
4. python3 app.py 

---

## 12. Project Summary

| Item | Detail |
|------|--------|
| Project Name | AirTech Airport Management System |
| Folder Name | airtechbyR |
| Language | Python |
| Framework | Flask |
| Database | Local File System (JSON) |
| Frontend | HTML, CSS, JavaScript |
| Total Pages | 9 (Dashboard + 6 management + 2 form pages) |
| Total Routes | 22 |
| Data Files | 4 JSON files |
| Modules | 6 (Flights, Passengers, Check-in, Baggage, Staff, Dashboard) |
| Port | 5000 |
| Theme | Dark / Professional Control Room |

---

*Report generated for AirTech Airport Management System — airtechbyR*
