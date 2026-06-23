# ==========================================
# DJANGO VIEWS - EDUCATIONAL VERSION
# ==========================================
# Views handle the logic between user requests and responses!
# - Function-based views (FBV): simple functions
# - Class-based views (CBV): reusable classes with built-in functionality
# ==========================================

# Import necessary Django modules
from django.shortcuts import render
from django.http import JsonResponse
from django.views.generic import (
    ListView,    # Shows a list of objects
    CreateView,  # Shows a form to create an object
    UpdateView,  # Shows a form to edit an object
    DeleteView   # Confirms deletion of an object
)
from django.urls import reverse_lazy  # For URL reversing in CBVs
from django.db import models
from .models import Salle, Cours, Reservation  # Import our models
from .forms import ReservationForm  # Import our custom Reservation form


# ==========================================
# DASHBOARD VIEW (FUNCTION-BASED, SIMPLE)
# ==========================================
def dashboard(request):
    """
    Dashboard view - shows REAL database-driven statistics!
    
    What this view does:
    1. Counts total rooms, courses, and reservations from database
    2. Counts salles in maintenance vs available
    3. Calculates occupation rate (simple metric)
    4. Passes ALL REAL data to the template
    5. Renders the dashboard HTML page
    
    All data is REAL from the database - NO fake static numbers!
    
    Parameters:
    - request: the HTTP request from the user
    
    Returns:
    - Rendered HTML response with REAL database context variables
    """
    # Get total counts from database
    total_salles = Salle.objects.count()
    total_cours = Cours.objects.count()
    total_reservations = Reservation.objects.count()
    
    # Count salles by state
    salles_non_disponibles = Salle.objects.filter(etat='non_disponible').count()
    salles_disponibles = Salle.objects.filter(etat='disponible').count()
    
    # Calculate simple occupation rate (example: % of possible slots filled - simplified)
    # For production, you might calculate based on time slots, but this is a start
    taux_occupation = 0
    if total_salles > 0 and total_reservations > 0:
        # Simple calculation: (reservations / (salles * 5 days * 8 hours)) * 100 (simplified)
        # For demonstration, let's do a simpler ratio
        taux_occupation = min(100, int((total_reservations / (total_salles * 10)) * 100))
    
    # Render the template with ALL REAL database data (context variables)
    return render(request, 'dashboard.html', {
        'total_salles': total_salles,
        'total_cours': total_cours,
        'total_reservations': total_reservations,
        'salles_non_disponibles': salles_non_disponibles,
        'salles_disponibles': salles_disponibles,
        'taux_occupation': taux_occupation,
    })


# ==========================================
# PLANNING VIEW (FUNCTION-BASED, SIMPLE)
# ==========================================
def planning(request):
    """
    Planning view for weekly and daily timetable with premium filter/search!
    
    What this view does:
    1. Gets all reservations, salles, cours, professeurs for filters
    2. Passes them to the template for display and filtering
    3. Template handles weekly/daily view and front-end filtering
    4. Adds week filtering based on selected date!
    
    Educational notes:
    - Context variables: Data passed from view to template (salles, cours, etc.)
    - View-to-template communication: View provides data, template displays/filters it
    - Queryset iteration: Template loops over objects with {% for %}
    """
    from datetime import datetime, timedelta
    
    # Get selected date from request, default to today
    selected_date_str = request.GET.get('date')
    if selected_date_str:
        try:
            selected_date = datetime.strptime(selected_date_str, '%Y-%m-%d').date()
        except ValueError:
            selected_date = datetime.now().date()
    else:
        selected_date = datetime.now().date()
    
    # Calculate week start (Monday) and end (Sunday)
    week_start = selected_date - timedelta(days=selected_date.weekday())
    week_end = week_start + timedelta(days=6)
    
    # Get reservations for the selected week
    reservations = Reservation.objects.filter(
        date__gte=week_start,
        date__lte=week_end
    ).select_related('salle', 'cours')
    
    salles = Salle.objects.all()
    cours = Cours.objects.all()
    
    # Get unique professors from Cours queryset
    professeurs = Cours.objects.values_list('professeur', flat=True).distinct()
    
    # Define days of the week
    jours = [
        ('1', 'Lundi'),
        ('2', 'Mardi'),
        ('3', 'Mercredi'),
        ('4', 'Jeudi'),
        ('5', 'Vendredi'),
        ('6', 'Samedi'),
        ('7', 'Dimanche'),
    ]
    
    # Pass all to template
    return render(request, 'planning.html', {
        'reservations': reservations,
        'salles': salles,
        'cours': cours,
        'professeurs': professeurs,
        'jours': jours,
        'selected_date': selected_date,
        'week_start': week_start,
        'week_end': week_end,
    })


# ==========================================
# CLASS-BASED VIEWS (CBVs) FOR CRUD
# ==========================================
"""
Why use Class-Based Views (CBVs)?
----------------------------------
1. Inheritance: Reuse common logic from parent classes (Django's built-in views)
2. Reusable code: Don't repeat the same code for every view!
3. Built-in functionality: Django provides ready-made classes for common tasks!

Roles of each CBV class we're using:
--------------------------------------
- ListView: Shows a list of objects (like all salles, all cours, all reservations)
- CreateView: Shows a form to create a new object
- UpdateView: Shows a form to edit an existing object
- DeleteView: Confirms deletion of an object
"""


# ==========================================
# SALLE VIEWS (ROOM)
# ==========================================
class SalleListView(ListView):
    """
    ListView: Displays ALL Salle (Room) objects in a list!
    
    What ListView does automatically (thanks to inheritance!):
    - Queries the database for all Salle objects
    - Sends them to the template as 'object_list' or 'salle_list'
    - Renders the template for us
    """
    model = Salle  # Which model to use for this view
    template_name = 'salles.html'  # Which template file to render
    context_object_name = 'salles'  # What variable name to use in the template


class SalleCreateView(CreateView):
    """
    CreateView: Displays a form to create a NEW Salle!
    
    What CreateView does automatically:
    - Shows a form with fields from the Salle model
    - Validates the form when the user submits it
    - Saves the new Salle to the database
    - Redirects to the success URL after saving
    """
    model = Salle
    template_name = 'salle_form.html'
    fields = ['nom', 'capacite', 'equipements', 'etat']  # Which fields to show in the form
    success_url = reverse_lazy('salles')  # Where to go after successful creation


class SalleUpdateView(UpdateView):
    """
    UpdateView: Displays a form to EDIT an existing Salle!
    
    What UpdateView does automatically:
    - Finds the Salle object by ID (primary key, pk) from the URL
    - Shows a form pre-filled with the existing data
    - Validates and saves the changes when submitted
    - Redirects to the success URL
    """
    model = Salle
    template_name = 'salle_form.html'
    fields = ['nom', 'capacite', 'equipements', 'etat']
    success_url = reverse_lazy('salles')


class SalleDeleteView(DeleteView):
    """
    DeleteView: Confirms DELETION of a Salle!
    
    What DeleteView does automatically:
    - Finds the Salle object by ID from the URL
    - Shows a confirmation page to the user
    - Deletes the object when the user confirms
    - Redirects to the success URL
    """
    model = Salle
    template_name = 'salle_confirm_delete.html'
    success_url = reverse_lazy('salles')


# ==========================================
# COURS VIEWS (COURSE)
# ==========================================
class CoursListView(ListView):
    """ListView for all Cours (Course) objects!"""
    model = Cours
    template_name = 'cours.html'
    context_object_name = 'cours'


class CoursCreateView(CreateView):
    """CreateView to add a new Cours!"""
    model = Cours
    template_name = 'cours_form.html'
    fields = ['nom', 'description', 'professeur']
    success_url = reverse_lazy('cours')


class CoursUpdateView(UpdateView):
    """UpdateView to edit an existing Cours!"""
    model = Cours
    template_name = 'cours_form.html'
    fields = ['nom', 'description', 'professeur']
    success_url = reverse_lazy('cours')


class CoursDeleteView(DeleteView):
    """DeleteView to remove a Cours!"""
    model = Cours
    template_name = 'cours_confirm_delete.html'
    success_url = reverse_lazy('cours')


# ==========================================
# RESERVATION VIEWS
# ==========================================
class ReservationListView(ListView):
    """ListView for all Reservation objects!"""
    model = Reservation
    template_name = 'reservations.html'
    context_object_name = 'reservations'


class ReservationCreateView(CreateView):
    """CreateView to add a new Reservation! (Conflict detection runs automatically!)"""
    model = Reservation
    template_name = 'reservation_form.html'
    form_class = ReservationForm  # Use our custom form with date picker!
    success_url = reverse_lazy('reservations')


class ReservationUpdateView(UpdateView):
    """UpdateView to edit an existing Reservation! (Conflict detection runs automatically!)"""
    model = Reservation
    template_name = 'reservation_form.html'
    form_class = ReservationForm  # Use our custom form with date picker!
    success_url = reverse_lazy('reservations')


class ReservationDeleteView(DeleteView):
    """DeleteView to remove a Reservation!"""
    model = Reservation
    template_name = 'reservation_confirm_delete.html'
    success_url = reverse_lazy('reservations')


# ==========================================
# API ENDPOINT: CHECK AVAILABILITY
# ==========================================
def check_availability(request):
    """
    API endpoint to check if a room is available for a given time slot.
    
    Query parameters:
    - salle: ID of the room
    - date: Date in YYYY-MM-DD format
    - heure_debut: Start time in HH:MM format
    - heure_fin: End time in HH:MM format
    - reservation_id (optional): ID of current reservation (for edits)
    
    Returns JSON with:
    - available: True if available, False otherwise
    - message: Error message if not available
    """
    if request.method != 'GET':
        return JsonResponse({'error': 'Method not allowed'}, status=405)
    
    salle_id = request.GET.get('salle')
    date_str = request.GET.get('date')
    heure_debut_str = request.GET.get('heure_debut')
    heure_fin_str = request.GET.get('heure_fin')
    reservation_id = request.GET.get('reservation_id')
    
    if not all([salle_id, date_str, heure_debut_str, heure_fin_str]):
        return JsonResponse({'error': 'Missing required parameters'}, status=400)
    
    try:
        from datetime import datetime, time
        
        salle = Salle.objects.get(pk=salle_id)
        date = datetime.strptime(date_str, '%Y-%m-%d').date()
        heure_debut = datetime.strptime(heure_debut_str, '%H:%M').time()
        heure_fin = datetime.strptime(heure_fin_str, '%H:%M').time()
        
        if salle.etat == 'non_disponible':
            return JsonResponse({
                'available': False,
                'message': f"La salle '{salle.nom}' est actuellement non disponible et ne peut pas être réservée."
            })
        
        if heure_fin <= heure_debut:
            return JsonResponse({
                'available': False,
                'message': "L'heure de fin doit être après l'heure de début."
            })
        
        conflicting_reservations = Reservation.objects.filter(
            salle=salle,
            date=date
        )
        
        if reservation_id:
            conflicting_reservations = conflicting_reservations.exclude(pk=reservation_id)
        
        has_conflict = conflicting_reservations.filter(
            (models.Q(heure_debut__lt=heure_fin) & 
             models.Q(heure_debut__gte=heure_debut)) |
            
            (models.Q(heure_fin__gt=heure_debut) & 
             models.Q(heure_fin__lte=heure_fin)) |
            
            (models.Q(heure_debut__lte=heure_debut) & 
             models.Q(heure_fin__gte=heure_fin))
        ).exists()
        
        if has_conflict:
            return JsonResponse({
                'available': False,
                'message': f"Cette salle est déjà réservée pour cette plage horaire."
            })
        
        return JsonResponse({'available': True})
        
    except Salle.DoesNotExist:
        return JsonResponse({'error': 'Room not found'}, status=404)
    except ValueError:
        return JsonResponse({'error': 'Invalid date or time format'}, status=400)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
