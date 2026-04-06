import os
import json
import uuid
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, jsonify

app = Flask(__name__)
app.secret_key = os.environ.get('SESSION_SECRET', 'airtechbyR-secret-2024')

DATA_DIR = os.path.join(os.path.dirname(__file__), 'data')

def ensure_data_dir():
    os.makedirs(DATA_DIR, exist_ok=True)

def load_data(filename):
    ensure_data_dir()
    filepath = os.path.join(DATA_DIR, filename)
    if not os.path.exists(filepath):
        return []
    with open(filepath, 'r') as f:
        return json.load(f)

def save_data(filename, data):
    ensure_data_dir()
    filepath = os.path.join(DATA_DIR, filename)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)

def get_id():
    return str(uuid.uuid4())[:8].upper()

def seed_data():
    if not load_data('flights.json'):
        flights = [
            {
                'id': 'FL001', 'flight_number': 'AT-101', 'origin': 'Karachi (KHI)',
                'destination': 'Lahore (LHE)', 'departure': '2026-04-07 08:00',
                'arrival': '2026-04-07 09:15', 'gate': 'A3', 'status': 'On Time',
                'aircraft': 'Boeing 737', 'capacity': 180, 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'FL002', 'flight_number': 'AT-205', 'origin': 'Islamabad (ISB)',
                'destination': 'Dubai (DXB)', 'departure': '2026-04-07 11:30',
                'arrival': '2026-04-07 14:45', 'gate': 'B7', 'status': 'Delayed',
                'aircraft': 'Airbus A320', 'capacity': 160, 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'FL003', 'flight_number': 'AT-312', 'origin': 'Lahore (LHE)',
                'destination': 'London (LHR)', 'departure': '2026-04-07 23:00',
                'arrival': '2026-04-08 04:30', 'gate': 'C2', 'status': 'On Time',
                'aircraft': 'Boeing 777', 'capacity': 350, 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'FL004', 'flight_number': 'AT-450', 'origin': 'Dubai (DXB)',
                'destination': 'Karachi (KHI)', 'departure': '2026-04-07 16:00',
                'arrival': '2026-04-07 19:30', 'gate': 'D1', 'status': 'Cancelled',
                'aircraft': 'Airbus A321', 'capacity': 170, 'created_at': datetime.now().isoformat()
            },
        ]
        save_data('flights.json', flights)

    if not load_data('passengers.json'):
        passengers = [
            {
                'id': 'P001', 'name': 'Ahmed Khan', 'ticket_number': 'TKT-78432',
                'flight_id': 'FL001', 'seat': '12A', 'checkin_status': 'Checked In',
                'boarding_status': 'Boarded', 'arrival_status': 'Arrived',
                'baggage_tag': 'BAG-001', 'passport': 'PK123456', 'phone': '0300-1234567',
                'email': 'ahmed@email.com', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'P002', 'name': 'Sara Ali', 'ticket_number': 'TKT-78433',
                'flight_id': 'FL001', 'seat': '15B', 'checkin_status': 'Checked In',
                'boarding_status': 'Boarded', 'arrival_status': 'Arrived',
                'baggage_tag': 'BAG-002', 'passport': 'PK234567', 'phone': '0311-9876543',
                'email': 'sara@email.com', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'P003', 'name': 'Omar Farooq', 'ticket_number': 'TKT-78501',
                'flight_id': 'FL002', 'seat': '7C', 'checkin_status': 'Not Checked In',
                'boarding_status': 'Not Boarded', 'arrival_status': 'Pending',
                'baggage_tag': '', 'passport': 'PK345678', 'phone': '0321-5554321',
                'email': 'omar@email.com', 'created_at': datetime.now().isoformat()
            },
        ]
        save_data('passengers.json', passengers)

    if not load_data('staff.json'):
        staff = [
            {
                'id': 'S001', 'name': 'Capt. Tariq Mehmood', 'role': 'Pilot',
                'employee_id': 'EMP-1001', 'flight_id': 'FL001', 'shift_start': '06:00',
                'shift_end': '14:00', 'status': 'On Duty', 'license': 'ATPL-PK-2210',
                'phone': '0333-1112233', 'email': 'tariq@airtech.pk', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'S002', 'name': 'Capt. Nadia Hussain', 'role': 'Co-Pilot',
                'employee_id': 'EMP-1002', 'flight_id': 'FL001', 'shift_start': '06:00',
                'shift_end': '14:00', 'status': 'On Duty', 'license': 'CPL-PK-3310',
                'phone': '0334-2223344', 'email': 'nadia@airtech.pk', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'S003', 'name': 'Bilal Akhtar', 'role': 'Cabin Crew',
                'employee_id': 'EMP-2001', 'flight_id': 'FL001', 'shift_start': '07:00',
                'shift_end': '15:00', 'status': 'On Duty', 'license': '',
                'phone': '0345-3334455', 'email': 'bilal@airtech.pk', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'S004', 'name': 'Zara Malik', 'role': 'Ground Staff',
                'employee_id': 'EMP-3001', 'flight_id': '', 'shift_start': '08:00',
                'shift_end': '16:00', 'status': 'On Duty', 'license': '',
                'phone': '0312-4445566', 'email': 'zara@airtech.pk', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'S005', 'name': 'Hassan Raza', 'role': 'Security',
                'employee_id': 'EMP-4001', 'flight_id': '', 'shift_start': '00:00',
                'shift_end': '08:00', 'status': 'Off Duty', 'license': '',
                'phone': '0303-5556677', 'email': 'hassan@airtech.pk', 'created_at': datetime.now().isoformat()
            },
        ]
        save_data('staff.json', staff)

    if not load_data('baggage.json'):
        baggage = [
            {
                'id': 'B001', 'tag': 'BAG-001', 'passenger_id': 'P001',
                'flight_id': 'FL001', 'weight': '23 kg', 'status': 'Collected',
                'location': 'Baggage Belt 3', 'type': 'Checked', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'B002', 'tag': 'BAG-002', 'passenger_id': 'P002',
                'flight_id': 'FL001', 'weight': '20 kg', 'status': 'Collected',
                'location': 'Baggage Belt 3', 'type': 'Checked', 'created_at': datetime.now().isoformat()
            },
            {
                'id': 'B003', 'tag': 'BAG-003', 'passenger_id': 'P003',
                'flight_id': 'FL002', 'weight': '18 kg', 'status': 'Check-In Counter',
                'location': 'Counter 4', 'type': 'Checked', 'created_at': datetime.now().isoformat()
            },
        ]
        save_data('baggage.json', baggage)

seed_data()


@app.route('/')
def dashboard():
    flights = load_data('flights.json')
    passengers = load_data('passengers.json')
    staff = load_data('staff.json')
    baggage = load_data('baggage.json')

    stats = {
        'total_flights': len(flights),
        'on_time': sum(1 for f in flights if f['status'] == 'On Time'),
        'delayed': sum(1 for f in flights if f['status'] == 'Delayed'),
        'cancelled': sum(1 for f in flights if f['status'] == 'Cancelled'),
        'total_passengers': len(passengers),
        'checked_in': sum(1 for p in passengers if p['checkin_status'] == 'Checked In'),
        'boarded': sum(1 for p in passengers if p['boarding_status'] == 'Boarded'),
        'total_staff': len(staff),
        'on_duty': sum(1 for s in staff if s['status'] == 'On Duty'),
        'total_baggage': len(baggage),
        'in_transit': sum(1 for b in baggage if b['status'] not in ['Collected']),
    }

    return render_template('dashboard.html', flights=flights, passengers=passengers,
                           staff=staff, baggage=baggage, stats=stats, now=datetime.now())


@app.route('/flights')
def flights():
    flights = load_data('flights.json')
    return render_template('flights.html', flights=flights)

@app.route('/flights/add', methods=['GET', 'POST'])
def add_flight():
    if request.method == 'POST':
        flights = load_data('flights.json')
        flight = {
            'id': 'FL' + get_id()[:3],
            'flight_number': request.form['flight_number'],
            'origin': request.form['origin'],
            'destination': request.form['destination'],
            'departure': request.form['departure'],
            'arrival': request.form['arrival'],
            'gate': request.form['gate'],
            'status': request.form['status'],
            'aircraft': request.form['aircraft'],
            'capacity': int(request.form.get('capacity', 0)),
            'created_at': datetime.now().isoformat()
        }
        flights.append(flight)
        save_data('flights.json', flights)
        flash('Flight added successfully!', 'success')
        return redirect(url_for('flights'))
    return render_template('flight_form.html', flight=None, action='Add')

@app.route('/flights/edit/<flight_id>', methods=['GET', 'POST'])
def edit_flight(flight_id):
    flights = load_data('flights.json')
    flight = next((f for f in flights if f['id'] == flight_id), None)
    if not flight:
        flash('Flight not found.', 'error')
        return redirect(url_for('flights'))
    if request.method == 'POST':
        flight['flight_number'] = request.form['flight_number']
        flight['origin'] = request.form['origin']
        flight['destination'] = request.form['destination']
        flight['departure'] = request.form['departure']
        flight['arrival'] = request.form['arrival']
        flight['gate'] = request.form['gate']
        flight['status'] = request.form['status']
        flight['aircraft'] = request.form['aircraft']
        flight['capacity'] = int(request.form.get('capacity', 0))
        save_data('flights.json', flights)
        flash('Flight updated successfully!', 'success')
        return redirect(url_for('flights'))
    return render_template('flight_form.html', flight=flight, action='Edit')

@app.route('/flights/delete/<flight_id>', methods=['POST'])
def delete_flight(flight_id):
    flights = load_data('flights.json')
    flights = [f for f in flights if f['id'] != flight_id]
    save_data('flights.json', flights)
    flash('Flight deleted.', 'success')
    return redirect(url_for('flights'))

@app.route('/flights/status/<flight_id>', methods=['POST'])
def update_flight_status(flight_id):
    flights = load_data('flights.json')
    flight = next((f for f in flights if f['id'] == flight_id), None)
    if flight:
        flight['status'] = request.form['status']
        save_data('flights.json', flights)
        flash('Flight status updated.', 'success')
    return redirect(url_for('flights'))


@app.route('/passengers')
def passengers():
    passengers = load_data('passengers.json')
    flights = load_data('flights.json')
    flights_map = {f['id']: f for f in flights}
    return render_template('passengers.html', passengers=passengers, flights_map=flights_map)

@app.route('/passengers/add', methods=['GET', 'POST'])
def add_passenger():
    flights = load_data('flights.json')
    if request.method == 'POST':
        passengers = load_data('passengers.json')
        pid = 'P' + get_id()[:5]
        bag_tag = 'BAG-' + get_id()[:4] if request.form.get('has_baggage') else ''
        passenger = {
            'id': pid,
            'name': request.form['name'],
            'ticket_number': request.form['ticket_number'],
            'flight_id': request.form['flight_id'],
            'seat': request.form['seat'],
            'checkin_status': 'Not Checked In',
            'boarding_status': 'Not Boarded',
            'arrival_status': 'Pending',
            'baggage_tag': bag_tag,
            'passport': request.form['passport'],
            'phone': request.form['phone'],
            'email': request.form.get('email', ''),
            'created_at': datetime.now().isoformat()
        }
        passengers.append(passenger)
        save_data('passengers.json', passengers)

        if bag_tag:
            baggage = load_data('baggage.json')
            bag = {
                'id': 'B' + get_id()[:5],
                'tag': bag_tag,
                'passenger_id': pid,
                'flight_id': request.form['flight_id'],
                'weight': request.form.get('baggage_weight', '0 kg'),
                'status': 'Check-In Counter',
                'location': 'Counter ' + request.form.get('checkin_counter', '1'),
                'type': 'Checked',
                'created_at': datetime.now().isoformat()
            }
            baggage.append(bag)
            save_data('baggage.json', baggage)

        flash('Passenger added successfully!', 'success')
        return redirect(url_for('passengers'))
    return render_template('passenger_form.html', passenger=None, flights=flights, action='Add')

@app.route('/passengers/edit/<passenger_id>', methods=['GET', 'POST'])
def edit_passenger(passenger_id):
    passengers = load_data('passengers.json')
    flights = load_data('flights.json')
    passenger = next((p for p in passengers if p['id'] == passenger_id), None)
    if not passenger:
        flash('Passenger not found.', 'error')
        return redirect(url_for('passengers'))
    if request.method == 'POST':
        passenger['name'] = request.form['name']
        passenger['ticket_number'] = request.form['ticket_number']
        passenger['flight_id'] = request.form['flight_id']
        passenger['seat'] = request.form['seat']
        passenger['passport'] = request.form['passport']
        passenger['phone'] = request.form['phone']
        passenger['email'] = request.form.get('email', '')
        save_data('passengers.json', passengers)
        flash('Passenger updated successfully!', 'success')
        return redirect(url_for('passengers'))
    return render_template('passenger_form.html', passenger=passenger, flights=flights, action='Edit')

@app.route('/passengers/delete/<passenger_id>', methods=['POST'])
def delete_passenger(passenger_id):
    passengers = load_data('passengers.json')
    passengers = [p for p in passengers if p['id'] != passenger_id]
    save_data('passengers.json', passengers)
    flash('Passenger removed.', 'success')
    return redirect(url_for('passengers'))

@app.route('/passengers/checkin/<passenger_id>', methods=['POST'])
def checkin_passenger(passenger_id):
    passengers = load_data('passengers.json')
    baggage = load_data('baggage.json')
    passenger = next((p for p in passengers if p['id'] == passenger_id), None)
    if passenger:
        passenger['checkin_status'] = 'Checked In'
        for bag in baggage:
            if bag['passenger_id'] == passenger_id:
                bag['status'] = 'Checked In - Loading'
                bag['location'] = 'Baggage Conveyor'
        save_data('passengers.json', passengers)
        save_data('baggage.json', baggage)
        flash(f'{passenger["name"]} checked in successfully!', 'success')
    return redirect(url_for('passengers'))

@app.route('/passengers/board/<passenger_id>', methods=['POST'])
def board_passenger(passenger_id):
    passengers = load_data('passengers.json')
    baggage = load_data('baggage.json')
    passenger = next((p for p in passengers if p['id'] == passenger_id), None)
    if passenger:
        passenger['boarding_status'] = 'Boarded'
        for bag in baggage:
            if bag['passenger_id'] == passenger_id:
                bag['status'] = 'On Board'
                bag['location'] = 'Aircraft Hold'
        save_data('passengers.json', passengers)
        save_data('baggage.json', baggage)
        flash(f'{passenger["name"]} boarded successfully!', 'success')
    return redirect(url_for('passengers'))

@app.route('/passengers/arrive/<passenger_id>', methods=['POST'])
def arrive_passenger(passenger_id):
    passengers = load_data('passengers.json')
    baggage = load_data('baggage.json')
    passenger = next((p for p in passengers if p['id'] == passenger_id), None)
    if passenger:
        passenger['arrival_status'] = 'Arrived'
        flight_id = passenger.get('flight_id', '')
        flights = load_data('flights.json')
        flight = next((f for f in flights if f['id'] == flight_id), None)
        belt = 'Belt 1'
        if flight:
            gate = flight.get('gate', 'A1')
            belt = 'Belt ' + gate[1] if len(gate) > 1 else 'Belt 1'
        for bag in baggage:
            if bag['passenger_id'] == passenger_id:
                bag['status'] = 'Ready for Collection'
                bag['location'] = belt
        save_data('passengers.json', passengers)
        save_data('baggage.json', baggage)
        flash(f'{passenger["name"]} arrived. Baggage sent to {belt}.', 'success')
    return redirect(url_for('passengers'))


@app.route('/staff')
def staff():
    staff = load_data('staff.json')
    flights = load_data('flights.json')
    flights_map = {f['id']: f for f in flights}
    return render_template('staff.html', staff=staff, flights_map=flights_map)

@app.route('/staff/add', methods=['GET', 'POST'])
def add_staff():
    flights = load_data('flights.json')
    if request.method == 'POST':
        staff = load_data('staff.json')
        member = {
            'id': 'S' + get_id()[:5],
            'name': request.form['name'],
            'role': request.form['role'],
            'employee_id': request.form['employee_id'],
            'flight_id': request.form.get('flight_id', ''),
            'shift_start': request.form['shift_start'],
            'shift_end': request.form['shift_end'],
            'status': request.form['status'],
            'license': request.form.get('license', ''),
            'phone': request.form['phone'],
            'email': request.form.get('email', ''),
            'created_at': datetime.now().isoformat()
        }
        staff.append(member)
        save_data('staff.json', staff)
        flash('Staff member added!', 'success')
        return redirect(url_for('staff'))
    return render_template('staff_form.html', member=None, flights=flights, action='Add')

@app.route('/staff/edit/<staff_id>', methods=['GET', 'POST'])
def edit_staff(staff_id):
    staff_list = load_data('staff.json')
    flights = load_data('flights.json')
    member = next((s for s in staff_list if s['id'] == staff_id), None)
    if not member:
        flash('Staff member not found.', 'error')
        return redirect(url_for('staff'))
    if request.method == 'POST':
        member['name'] = request.form['name']
        member['role'] = request.form['role']
        member['employee_id'] = request.form['employee_id']
        member['flight_id'] = request.form.get('flight_id', '')
        member['shift_start'] = request.form['shift_start']
        member['shift_end'] = request.form['shift_end']
        member['status'] = request.form['status']
        member['license'] = request.form.get('license', '')
        member['phone'] = request.form['phone']
        member['email'] = request.form.get('email', '')
        save_data('staff.json', staff_list)
        flash('Staff member updated!', 'success')
        return redirect(url_for('staff'))
    return render_template('staff_form.html', member=member, flights=flights, action='Edit')

@app.route('/staff/delete/<staff_id>', methods=['POST'])
def delete_staff(staff_id):
    staff_list = load_data('staff.json')
    staff_list = [s for s in staff_list if s['id'] != staff_id]
    save_data('staff.json', staff_list)
    flash('Staff member removed.', 'success')
    return redirect(url_for('staff'))


@app.route('/baggage')
def baggage():
    baggage = load_data('baggage.json')
    passengers = load_data('passengers.json')
    flights = load_data('flights.json')
    passengers_map = {p['id']: p for p in passengers}
    flights_map = {f['id']: f for f in flights}
    return render_template('baggage.html', baggage=baggage,
                           passengers_map=passengers_map, flights_map=flights_map)

@app.route('/baggage/update/<bag_id>', methods=['POST'])
def update_baggage(bag_id):
    baggage = load_data('baggage.json')
    bag = next((b for b in baggage if b['id'] == bag_id), None)
    if bag:
        bag['status'] = request.form['status']
        bag['location'] = request.form['location']
        save_data('baggage.json', baggage)
        flash('Baggage status updated!', 'success')
    return redirect(url_for('baggage'))

@app.route('/baggage/collect/<bag_id>', methods=['POST'])
def collect_baggage(bag_id):
    baggage = load_data('baggage.json')
    bag = next((b for b in baggage if b['id'] == bag_id), None)
    if bag:
        bag['status'] = 'Collected'
        bag['location'] = 'Collected by Passenger'
        save_data('baggage.json', baggage)
        flash('Baggage marked as collected!', 'success')
    return redirect(url_for('baggage'))


@app.route('/checkin')
def checkin():
    passengers = load_data('passengers.json')
    flights = load_data('flights.json')
    baggage = load_data('baggage.json')
    flights_map = {f['id']: f for f in flights}
    passengers_map = {p['id']: p for p in passengers}
    return render_template('checkin.html', passengers=passengers, flights_map=flights_map,
                           baggage=baggage, passengers_map=passengers_map)


@app.route('/api/stats')
def api_stats():
    flights = load_data('flights.json')
    passengers = load_data('passengers.json')
    staff = load_data('staff.json')
    baggage = load_data('baggage.json')
    return jsonify({
        'flights': {
            'total': len(flights),
            'on_time': sum(1 for f in flights if f['status'] == 'On Time'),
            'delayed': sum(1 for f in flights if f['status'] == 'Delayed'),
            'cancelled': sum(1 for f in flights if f['status'] == 'Cancelled'),
        },
        'passengers': {
            'total': len(passengers),
            'checked_in': sum(1 for p in passengers if p['checkin_status'] == 'Checked In'),
            'boarded': sum(1 for p in passengers if p['boarding_status'] == 'Boarded'),
            'arrived': sum(1 for p in passengers if p['arrival_status'] == 'Arrived'),
        },
        'staff': {
            'total': len(staff),
            'on_duty': sum(1 for s in staff if s['status'] == 'On Duty'),
        },
        'baggage': {
            'total': len(baggage),
            'collected': sum(1 for b in baggage if b['status'] == 'Collected'),
            'in_transit': sum(1 for b in baggage if b['status'] not in ['Collected']),
        }
    })


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
