# QuickSky – Flight Management System

A Django portfolio application for searching flights, registering users, selecting seats, and managing reservations. This is a demonstration, not a live airline or payment system.

## Features
- Registration, login, logout and profile
- Flight search by route and date
- Seat selection based on flight capacity (six seats per row, up to 594 seats)
- Database uniqueness constraint to prevent duplicate seat reservations
- Booking confirmation and cancellation restricted to the booking owner
- Responsive CSS and Django admin

## Setup (Windows / VS Code)
Requires Python 3.10–3.14 with a compatible Django 5.2 release.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_flights
python manage.py runserver
```

Open http://127.0.0.1:8000/flights/home/ to search, or http://127.0.0.1:8000/admin/ to manage flights. Demo flights use tomorrow's date (Hyderabad to Mumbai and Bengaluru).

## Tests
```bash
python manage.py check
python manage.py test
```

## Configuration
The default settings are for local development only. For deployment, set `DJANGO_DEBUG=0`, a private `DJANGO_SECRET_KEY`, and `DJANGO_ALLOWED_HOSTS` (comma-separated). Production requires additional HTTPS, static file and database configuration. The original private database is excluded; migrations create a fresh database.

## Stack
Python, Django, SQLite, Django ORM, HTML, CSS, Django templates.

## Project Output

### 1. Login Page
![Login Page](screenshots/login.png)

### 2. User Registration Page
![Registration Page](screenshots/register.png)

### 3. Flight Search Page
![Flight Search](screenshots/flight-search.png)

### 4. Available Flights
![Available Flights](screenshots/available-flights.png)

### 5. Seat Selection
![Seat Selection](screenshots/seat-selection.png)

### 6. Booking Confirmation
![Booking Confirmation](screenshots/booking-confirmation.png)

### 7. My Bookings
![My Bookings](screenshots/my-bookings.png)

### 8. Admin Dashboard
![Admin Dashboard](screenshots/admin-dashboard.png)
