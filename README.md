# Academic Scheduling System 📅🏫

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)
[![Django](https://img.shields.io/badge/Django-6.0.5-092E20?logo=django)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.14+-3776AB?logo=python)](https://www.python.org/)

A robust, enterprise-ready classroom scheduling and timetable management application built with Python and Django. This system utilizes Django's **Model-View-Template (MVT)** architecture and features a transactional validation layer to solve the primary operational pain point of academic institutions: resource allocation and schedule conflicts.

---

## 🏛️ Business Value

Classroom and course scheduling is an NP-hard optimization problem. Manual coordination is prone to human error, resulting in:
- **Double-booked classrooms** that disrupt lectures and waste academic hours.
- **Underutilized capacity**, where small classes occupy large lecture halls.
- **Resource scheduling overhead** for administrative staff.

This system provides a digital single source of truth that completely automates classroom availability checks. By performing transactional conflict-detection at the database boundaries, the application guarantees **100% schedules security**—ensuring no room can ever be double-booked.

---

## 🚀 Key Features

1. **Intelligent Overlap Prevention**: Transactional validation prevents booking conflicts in the same room on the same day during overlapping hours.
2. **Dynamic Operations Dashboard**: Real-time stats counting active rooms, courses, reservations, and calculating overall room occupancy rates.
3. **Interactive Timetable/Planning Grid**: A weekly calendar view supporting advanced search filters for classrooms, professors, and subjects.
4. **Maintenance Mode Registry**: Allows administrators to mark classrooms as "Unavailable" (Non disponible), immediately restricting any new reservations.
5. **Real-time Availability API**: Public API endpoint allowing frontends or third-party tools to verify room availability prior to form submission.
6. **Fully Audited Django Admin Interface**: Customized panel for administrative operations with support for user profile pictures.

---

## 📷 Screenshots

### 📊 Real-time Dashboard
![Dashboard](docs/screenshots/dashboard.png)

### 📅 Timetable / Weekly Planning
![Timetable Planning](docs/screenshots/planning.png)

### 🏫 Room Management (Salles)
![Rooms List](docs/screenshots/salles.png)

### 📝 Reservation Registry
![Reservations List](docs/screenshots/reservations.png)

---

## 📐 Architecture & Request Lifecycle

The application adheres strictly to Django's **Model-View-Template (MVT)** architecture:

```
                  ┌──────────────────────────────────────────────┐
                  │                 User Browser                 │
                  └───────────────┬──────────────▲───────────────┘
                                  │ HTTP         │ Rendered HTML
                             Request   │         │ / JSON Response
                                  ▼              │
                  ┌──────────────────────────────┴───────────────┐
                  │                URL Dispatcher                │
                  │            (scheduling_app/urls.py)          │
                  └───────────────┬──────────────────────────────┘
                                  │ Route Matches
                                  ▼
                  ┌──────────────────────────────────────────────┐
                  │                    Views                     │
                  │             (core/views.py)                  │
                  └───────────────┬──────────────▲───────────────┘
                     Query ORM    │              │ Context Data
                     (QuerySet)   ▼              │ (Python objects)
                  ┌─────────────────┐     ┌──────┴───────────────┐
                  │     Models      │     │      Templates       │
                  │ (core/models.py)│     │     (templates/)     │
                  └───────┬─────────┘     └──────────────────────┘
                  Translate │ ORM SQL
                            ▼
                  ┌─────────────────┐
                  │ SQLite Database │
                  │  (db.sqlite3)   │
                  └─────────────────┘
```

### Request Lifecycle Example (`/reservations/`):
1. **Request**: Browser requests `http://127.0.0.1:8000/reservations/`.
2. **Routing**: The URL Dispatcher matches the path to `ReservationListView` in `core/urls.py`.
3. **Controller**: `ReservationListView` (in `core/views.py`) queries the data model using `Reservation.objects.all()`.
4. **Data Access (ORM)**: Django ORM translates the Python statement to SQL: `SELECT * FROM core_reservation;` and queries `db.sqlite3`.
5. **Validation & Context**: Django returns a QuerySet of Python objects; the View forwards them to the template context.
6. **Presentation**: The Django template engine parses `templates/reservations.html` and renders dynamic HTML, returning it as an HTTP response to the browser.

---

## 📊 UML Class Diagram

This conceptual class diagram represents the logical relationships and behaviors defined in the database design:

```mermaid
classDiagram
    direction LR

    class Salle {
        +int id
        +string nom
        +int capacite
        +string type
        +ajouter()
        +modifier()
        +supprimer()
        +afficher()
    }

    class Cours {
        +int id
        +string matiere
        +string professeur
        +string jour
        +time heure_debut
        +time heure_fin
        +string groupe
        +Salle salle
        +ajouter()
        +modifier()
        +supprimer()
        +afficher()
        +filtrerParJour()
        +filtrerParSalle()
        +verifierConflitHoraire()
    }

    class Reservation {
        +int id
        +Cours cours
        +Salle salle
        +date date_reservation
        +time heure_debut
        +time heure_fin
        +ajouter()
        +supprimer()
        +afficherReservationsSalle()
        +verifierConflitHoraire()
    }

    Salle "1" -- "*" Cours : contient
    Salle "1" -- "*" Reservation : possede
    Cours "1" -- "0..1" Reservation : associe
```

> **Note**: While the conceptual design links `Cours` directly to `Salle` and `Reservation` logically, the physical implementation in `core/models.py` uses direct ForeignKeys from the `Reservation` model to both `Salle` (Room) and `Cours` (Course) to allow dynamic room booking changes independent of course registries.

---

## 🛠️ Technology Stack

- **Backend**: Python 3.14+, Django 6.0.5 (MVT architecture)
- **Database**: SQLite (Self-contained, local relational database)
- **Frontend Styling**: HTML5, CSS3, with Responsive design and Bootstrap classes
- **Validation**: Django Forms & Custom Model `clean()` method

---

## ⚙️ Configuration & Environment Variables

The project supports local environment variables to keep secrets secure.

Template variables are listed in `.env.example`:
```bash
DJANGO_SECRET_KEY=replace-this-with-a-secure-random-value
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
```

### Automatic `.env` Loader
To avoid adding heavy third-party dependencies, a standard-library `.env` parser has been integrated into `manage.py`. When a `.env` file exists at the root directory, it is loaded automatically.

---

## 📦 Installation & Setup

1. **Clone the Repository**:
   ```bash
   git clone https://github.com/ISMEG-ZAKARIA/Academic-Scheduling-System.git
   cd Academic-Scheduling-System
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup Environment File**:
   Copy `.env.example` to `.env` and configure your settings:
   ```bash
   cp .env.example .env
   ```

5. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Seed Initial Test Data** (Optional):
   ```bash
   python create_test_data.py
   ```

7. **Create a Superuser** (For Admin Panel):
   ```bash
   python manage.py createsuperuser
   ```

8. **Start the Server**:
   ```bash
   python manage.py runserver
   ```
   Open `http://127.0.0.1:8000/` in your browser. Access the admin dashboard at `http://127.0.0.1:8000/admin/`.

---

## 🧪 Running Unit Tests

Verify the scheduling logic, validations, and edge cases:
```bash
python manage.py test
```

---

## 📂 Folder Structure

```
Academic-Scheduling-System/
├── Conception/                 # Architecture & Conception Docs
│   └── requirements-specification.docx
├── docs/                       # Project Documentation Assets
│   ├── screenshots/            # App screenshots for README
│   └── uml/                    # Conceptual UML diagrams
├── core/                       # Core Django Application
│   ├── migrations/             # Relational Database Migrations
│   ├── models.py               # Data Models (M in MVT)
│   ├── views.py                # Controller Logic (V in MVT)
│   ├── forms.py                # Admin/User Form Validations
│   ├── urls.py                 # Application Route Definitions
│   └── tests.py                # Automated Unit Tests
├── scheduling_app/             # Project Settings Folder
│   ├── settings.py             # Global settings
│   ├── urls.py                 # Root URL configuration
│   ├── wsgi.py                 # WSGI Entry Point
│   └── asgi.py                 # ASGI Entry Point
├── static/                     # CSS / Javascript Static Assets
├── templates/                  # HTML Templates (T in MVT)
├── db.sqlite3                  # Local relational database
├── manage.py                   # Django Management CLI
├── requirements.txt            # System dependencies
├── .gitignore                  # Git Ignore Pattern Config
├── .env.example                # Shell environment templates
├── LICENSE                     # MIT License
└── README.md                   # Project Documentation
```

---

## 💡 Technical Decisions

- **Model-Level Validation (`clean()`)**: Overlapping reservation checks are coded inside `Reservation.clean()`. By validating at the Model level rather than the Form layer, validation applies globally—whether reservations are created through the Admin interface, a standard User form, an API, or the Python shell.
- **Standard Library Environment Loading**: A lightweight, standard-library `.env` parser is embedded in `manage.py`. This avoids adding external package dependencies (`python-dotenv`, `django-environ`) and maintains a minimal dependency chain.
- **Relational Integrity**: Deletion of classrooms (`Salle`) cascade-deletes reservations via `on_delete=models.CASCADE` to maintain strict relational database integrity.

---

## 🚀 Future Improvements

- **Interactive Visual Calendar**: Integrate FullCalendar.js for drag-and-drop booking.
- **Advanced Optimization Algorithms**: Integrate an automated timetabling solver using genetic algorithms to generate optimal timetables based on classroom capacities and lecturer availability constraints.
- **SSO Authentication**: Support OAuth2/SSO for university student and teacher credentials.

---

## 📄 License

Distributed under the MIT License. See [LICENSE](file:///c:/Users/Devill/Downloads/DJANGO%20PROJECT/LICENSE) for more details.

---

## 👤 Author

**Zakaria Ismeg**
- GitHub: [@ISMEG-ZAKARIA](https://github.com/ISMEG-ZAKARIA)
- LinkedIn: [Zakaria Ismeg](https://www.linkedin.com/in/zakaria-ismeg/)
