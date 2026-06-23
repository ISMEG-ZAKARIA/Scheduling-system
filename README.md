# Django Scheduling System

Professional classroom reservation system built with Django, featuring automatic conflict detection, real-time availability checks, and a clean MVT architecture.

## Overview

This system solves the problem of efficiently managing classroom reservations in an academic environment. Built using Django's Model-View-Template (MVT) architecture, it enforces data integrity through model-layer validation and provides an intuitive interface for managing rooms, courses, and reservations.

## Features

- **Room Management**: Add, edit, and delete classrooms with capacity and equipment information
- **Course Management**: Organize courses with professor assignments
- **Reservation System**: Book rooms with automatic conflict detection
- **Real-time Availability API**: REST endpoint for checking room availability
- **Planning View**: Weekly and daily timetable display
- **Dashboard Analytics**: Real-time statistics on room usage
- **Maintenance Status**: Mark rooms as unavailable for maintenance

## Technology Stack

- **Backend**: Django 6.0.5
- **Database**: SQLite (development, easily swappable for PostgreSQL/MySQL)
- **Image Handling**: Pillow
- **Architecture**: Model-View-Template (MVT)

## System Architecture

The application follows Django's Model-View-Template pattern for clear separation of concerns:

- **Models**: Represent database entities (Room, Course, Reservation) with built-in validation
- **Views**: Handle request processing using both class-based views (for CRUD operations) and function-based views (for custom logic)
- **Templates**: Render HTML responses with data from views

## Database Design

Core entities:

- **Salle (Room)**:
  - `nom`: Room name
  - `capacite`: Capacity
  - `equipements`: Available equipment
  - `etat`: Availability status (available / unavailable)

- **Cours (Course)**:
  - `nom`: Course name
  - `description`: Course description
  - `professeur`: Professor name

- **Reservation**:
  - `salle`: Foreign key to Salle
  - `cours`: Foreign key to Cours (optional)
  - `nom_cours`: Free-text course name
  - `professeur`: Free-text professor name
  - `date`: Reservation date
  - `heure_debut`: Start time
  - `heure_fin`: End time

## UML Diagrams

- [Class Diagram](docs/uml/class-diagram.mmd)
- [Use Case - Rooms & Courses](docs/uml/use-case-rooms-courses.jpeg)
- [Use Case - Reservations & Planning](docs/uml/use-case-reservations-planning.jpeg)

## Technical Highlights

### Conflict Detection Logic

The Reservation model implements robust conflict detection using Django's `clean()` method:
```python
def clean(self):
    # Check if room is available
    if self.salle.etat == 'non_disponible':
        raise ValidationError(...)
    
    # Validate time order
    if self.heure_fin <= self.heure_debut:
        raise ValidationError(...)
    
    # Check for overlapping reservations
    conflicting_reservations = Reservation.objects.filter(
        salle=self.salle,
        date=self.date
    )
    
    if self.pk:
        conflicting_reservations = conflicting_reservations.exclude(pk=self.pk)
    
    has_conflict = conflicting_reservations.filter(
        (models.Q(heure_debut__lt=self.heure_fin) & models.Q(heure_debut__gte=self.heure_debut)) |
        (models.Q(heure_fin__gt=self.heure_debut) & models.Q(heure_fin__lte=self.heure_fin)) |
        (models.Q(heure_debut__lte=self.heure_debut) & models.Q(heure_fin__gte=self.heure_fin))
    ).exists()
    
    if has_conflict:
        raise ValidationError(...)
```

### API Endpoints

- **Check Availability**: `GET /check-availability/` with query parameters for room, date, and time

## Project Structure

```
scheduling_app/
├── core/                      # Main application
│   ├── models.py             # Database models
│   ├── views.py              # View logic
│   ├── forms.py              # Form definitions
│   ├── urls.py               # URL routing
│   └── migrations/           # Database migrations
├── docs/                     # Documentation and assets
│   ├── screenshots/
│   └── uml/
├── templates/                # HTML templates
├── static/                   # Static files (CSS, images)
└── scheduling_app/           # Project settings
    ├── settings.py
    └── urls.py
```

## Installation Guide

1. **Clone the repository**:
   ```bash
   git clone https://github.com/ISMEG-ZAKARIA/django-scheduling-system.git
   cd django-scheduling-system
   ```

2. **Create and activate a virtual environment**:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (copy `.env.example` to `.env` and update values):
   ```
   DJANGO_SECRET_KEY=your-secret-key
   DJANGO_DEBUG=True
   DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
   ```

5. **Apply migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser** (for admin access):
   ```bash
   python manage.py createsuperuser
   ```

7. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

## Configuration Guide

All configuration is managed through environment variables defined in `.env` file.

## Environment Variables

- `DJANGO_SECRET_KEY`: Django secret key (required for production)
- `DJANGO_DEBUG`: Debug mode (True/False)
- `DJANGO_ALLOWED_HOSTS`: Comma-separated list of allowed hosts

## Future Improvements

- User authentication and role-based access control
- Email notifications for reservation confirmations
- Advanced filtering and search capabilities
- Integration with calendar systems
- Docker containerization
- PostgreSQL/MySQL database support for production

## Lessons Learned

- **Model-layer validation**: Best practice to enforce data integrity everywhere the model is used
- **Class-based views**: Reduce code duplication for common CRUD operations
- **QuerySet laziness**: Improves performance by deferring database queries until necessary
- **Migrations**: Essential for safe schema versioning and team collaboration

## License

MIT License

## Author

ISMEG-ZAKARIA
