# ==========================================
# DJANGO URLS - EDUCATIONAL VERSION
# ==========================================
# URLs map browser addresses (like /salles/) to views!
# Each path() connects a URL to a view function or class
# ==========================================

# Import Django's path function and our views
from django.urls import path
from . import views  # Import all views from the current app


# ==========================================
# URL PATTERNS LIST
# ==========================================
urlpatterns = [
    # ==========================================
    # API ENDPOINTS
    # ==========================================
    path(
        'api/check-availability/',
        views.check_availability,
        name='check_availability'
    ),
    
    # ==========================================
    # HOMEPAGE & PLANNING
    # ==========================================
    path(
        '',  # Empty string = homepage (root URL, like http://localhost:8000/)
        views.dashboard,  # Which view to call
        name='dashboard'  # A name we can use to refer to this URL in templates
    ),
    
    path(
        'planning/',  # URL for planning page
        views.planning,  # Planning view
        name='planning'  # Name for URL reversing
    ),
    
    # ==========================================
    # SALLE URLs (ROOM)
    # ==========================================
    path(
        'salles/',  # List all rooms
        views.SalleListView.as_view(),  # CBV needs .as_view()!
        name='salles'
    ),
    
    path(
        'salles/ajouter/',  # Add a new room
        views.SalleCreateView.as_view(),
        name='salle_ajouter'
    ),
    
    path(
        'salles/<int:pk>/modifier/',  # Edit an existing room (pk = primary key, room ID)
        views.SalleUpdateView.as_view(),
        name='salle_modifier'
    ),
    
    path(
        'salles/<int:pk>/supprimer/',  # Delete a room
        views.SalleDeleteView.as_view(),
        name='salle_supprimer'
    ),
    
    # ==========================================
    # COURS URLs (COURSE)
    # ==========================================
    path(
        'cours/',  # List all courses
        views.CoursListView.as_view(),
        name='cours'
    ),
    
    path(
        'cours/ajouter/',  # Add a new course
        views.CoursCreateView.as_view(),
        name='cours_ajouter'
    ),
    
    path(
        'cours/<int:pk>/modifier/',  # Edit an existing course
        views.CoursUpdateView.as_view(),
        name='cours_modifier'
    ),
    
    path(
        'cours/<int:pk>/supprimer/',  # Delete a course
        views.CoursDeleteView.as_view(),
        name='cours_supprimer'
    ),
    
    # ==========================================
    # RESERVATION URLs
    # ==========================================
    path(
        'reservations/',  # List all reservations
        views.ReservationListView.as_view(),
        name='reservations'
    ),
    
    path(
        'reservations/ajouter/',  # Add a new reservation
        views.ReservationCreateView.as_view(),
        name='reservation_ajouter'
    ),
    
    path(
        'reservations/<int:pk>/modifier/',  # Edit an existing reservation
        views.ReservationUpdateView.as_view(),
        name='reservation_modifier'
    ),
    
    path(
        'reservations/<int:pk>/supprimer/',  # Delete a reservation
        views.ReservationDeleteView.as_view(),
        name='reservation_supprimer'
    ),
]
