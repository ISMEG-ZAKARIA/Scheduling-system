# ==========================================
# DJANGO MODELS - EDUCATIONAL VERSION
# ==========================================
# Django models are Python classes that represent database tables!
# Each class = a database table
# Each attribute = a column in the table
# ==========================================

# Import Django's model module, ValidationError, and User model
from django.db import models
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User  # Import Django's built-in User model


# ==========================================
# PROFILE MODEL (FOR ADMIN PROFILE PICTURE)
# ==========================================
class Profile(models.Model):
    """
    Model to extend Django's built-in User with a profile picture!
    
    What this model does:
    - Links one-to-one with Django's User model
    - Adds a profile_picture field for user-uploaded images
    """
    # One-to-One link to User: each User has one Profile, each Profile has one User
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,  # If User is deleted, delete Profile too
        related_name='profile'
    )
    
    # Profile picture field: stores uploaded images in 'profile_pics/' folder
    profile_picture = models.ImageField(
        upload_to='profile_pics/',  # Where to store the uploaded images
        blank=True,  # Allow this field to be empty
        null=True,   # Allow NULL in database
        verbose_name="Photo de profil"
    )

    # String representation: shows username
    def __str__(self):
        return f"Profil de {self.user.username}"


# ==========================================
# SALLE MODEL (ROOM)
# ==========================================
class Salle(models.Model):
    """
    Model to represent a classroom (Salle in French).
    
    What this model does:
    - Stores information about each room
    - Has fields for name, capacity, equipment, and state
    - Automatically creates a database table called 'core_salle'
    """
    
    # Choices for room state
    ETAT_CHOICES = [
        ('disponible', 'Disponible'),
        ('non_disponible', 'Non disponible'),
    ]
    
    # Field 1: Nom (Name) - short text, max 100 characters
    nom = models.CharField(
        max_length=100,  # Maximum length of the name
        verbose_name="Nom de la salle"  # Human-readable name for admin
    )
    
    # Field 2: Capacité (Capacity) - integer (number of seats)
    capacite = models.IntegerField(
        verbose_name="Capacité de la salle"
    )
    
    # Field 3: Équipements (Equipment) - long text, can be blank/empty
    equipements = models.TextField(
        blank=True,  # Allows this field to be empty in forms
        null=True,   # Allows NULL in database
        verbose_name="Équipements disponibles"
    )
    
    # Field 4: État (State) - available or in maintenance
    etat = models.CharField(
        max_length=20,
        choices=ETAT_CHOICES,
        default='disponible',  # Default state is available
        verbose_name="État de la salle"
    )

    # ==========================================
    # STRING REPRESENTATION
    # ==========================================
    def __str__(self):
        """
        Return a string representation of the Salle object!
        
        Why this is useful:
        - Shows a readable name in the Django admin
        - Makes debugging easier
        - Used when you print the object
        """
        return self.nom  # Return the room's name


# ==========================================
# COURS MODEL (COURSE)
# ==========================================
class Cours(models.Model):
    """
    Model to represent a course (Cours in French).
    
    What this model does:
    - Stores information about each course
    - Has fields for name, description, and professor
    - Creates a database table called 'core_cours'
    """
    
    # Field 1: Nom (Name) - short text, max 100 characters
    nom = models.CharField(
        max_length=100,
        verbose_name="Nom du cours"
    )
    
    # Field 2: Description - long text, can be blank/empty
    description = models.TextField(
        blank=True,
        null=True,
        verbose_name="Description du cours"
    )
    
    # Field 3: Professeur (Professor) - short text, max 100 characters
    professeur = models.CharField(
        max_length=100,
        verbose_name="Nom du professeur"
    )

    # ==========================================
    # STRING REPRESENTATION
    # ==========================================
    def __str__(self):
        """Return string representation of Cours (shows course name)."""
        return self.nom


# ==========================================
# RESERVATION MODEL
# ==========================================
class Reservation(models.Model):
    """
    Model to represent a reservation (Réservation in French).
    
    What this model does:
    - Stores bookings of rooms for courses
    - Links to Salle and Cours using ForeignKey
    - Has date, start time, and end time
    - Includes conflict detection (prevents double-booking!)
    - Creates database table called 'core_reservation'
    """
    
    # ==========================================
    # FIELDS
    # ==========================================
    
    # Field 1: Salle (Room) - ForeignKey links to Salle model!
    # ForeignKey means "many reservations can link to one room"
    salle = models.ForeignKey(
        Salle,  # Which model this foreign key points to
        on_delete=models.CASCADE,  # If room is deleted, delete all its reservations
        verbose_name="Salle réservée"
    )
    
    # Field 2: Nom du cours (Course name) - Free text field, professors can type anything!
    nom_cours = models.CharField(
        max_length=200,
        verbose_name="Nom du cours",
        help_text="Ex: Analyse Mathématique S3",
        blank=True,
        null=True
    )
    
    # Field 3: Professeur - Free text field for professor name
    professeur = models.CharField(
        max_length=100,
        verbose_name="Nom du professeur",
        help_text="Ex: Prof. Durand",
        blank=True,
        null=True
    )
    
    # Field 4: Cours (Course) - ForeignKey links to Cours model (optional for backward compatibility)
    cours = models.ForeignKey(
        Cours,
        on_delete=models.CASCADE,
        verbose_name="Cours (optionnel)",
        blank=True,
        null=True
    )
    
    # Field 5: Date - date of the reservation
    date = models.DateField(
        verbose_name="Date de la réservation"
    )
    
    # Field 4: Heure début (Start time) - time the reservation starts
    heure_debut = models.TimeField(
        verbose_name="Heure de début"
    )
    
    # Field 5: Heure fin (End time) - time the reservation ends
    heure_fin = models.TimeField(
        verbose_name="Heure de fin"
    )

    # ==========================================
    # STRING REPRESENTATION
    # ==========================================
    def __str__(self):
        """Return string representation of Reservation (shows course - room)."""
        return f"{self.nom_cours} - {self.salle.nom}"

    # ==========================================
    # CLEAN METHOD - VALIDATION & CONFLICT DETECTION
    # ==========================================
    def clean(self):
        """
        Intelligent conflict detection for schedule reservations!
        
        What this method does:
        0. Checks if the selected salle is in maintenance
        1. Validates that end time is after start time
        2. Checks for overlapping reservations in the same room on the same day
        3. Raises ValidationError if any conflict is found
        
        This method is called automatically by Django:
        - When saving in the admin interface
        - When using ModelForms
        """
        
        # ==========================================
        # STEP 0: CHECK IF SALLE IS NOT AVAILABLE
        # ==========================================
        if self.salle.etat == 'non_disponible':
            raise ValidationError(f"La salle '{self.salle.nom}' est actuellement non disponible et ne peut pas être réservée.")
        
        # ==========================================
        # STEP 1: BASIC VALIDATION - END TIME > START TIME
        # ==========================================
        # Make sure the reservation doesn't end before it starts!
        if self.heure_fin <= self.heure_debut:
            raise ValidationError("L'heure de fin doit être après l'heure de début.")
        
        # ==========================================
        # STEP 2: CREATE QUERYSET TO FIND POTENTIAL CONFLICTS
        # ==========================================
        # QuerySet = a collection of objects from the database (like a SELECT query)
        # Start with ALL reservations for the SAME ROOM and SAME DATE!
        conflicting_reservations = Reservation.objects.filter(
            salle=self.salle,  # Same room as current reservation
            date=self.date     # Same day as current reservation
        )
        
        # ==========================================
        # STEP 3: EXCLUDE CURRENT RESERVATION IF EDITING
        # ==========================================
        # If we're editing an existing reservation (has a primary key pk),
        # exclude it from the conflict check! (We don't want to conflict with ourselves!)
        if self.pk:
            conflicting_reservations = conflicting_reservations.exclude(pk=self.pk)
        
        # ==========================================
        # STEP 4: CHECK FOR TIME OVERLAPS!
        # ==========================================
        # A reservation conflicts if ANY of these are true:
        # 1. Other reservation starts inside our time range
        # 2. Other reservation ends inside our time range
        # 3. Other reservation completely surrounds our time range
        # 
        # We use Q() objects to combine OR conditions!
        # | = OR, & = AND
        
        has_conflict = conflicting_reservations.filter(
            # Scenario 1: Overlap because other starts in our range
            (models.Q(heure_debut__lt=self.heure_fin) & 
             models.Q(heure_debut__gte=self.heure_debut)) |
            
            # Scenario 2: Overlap because other ends in our range
            (models.Q(heure_fin__gt=self.heure_debut) & 
             models.Q(heure_fin__lte=self.heure_fin)) |
            
            # Scenario 3: Overlap because other completely surrounds ours
            (models.Q(heure_debut__lte=self.heure_debut) & 
             models.Q(heure_fin__gte=self.heure_fin))
        ).exists()  # exists() = efficient! Returns True immediately if any match
        
        # ==========================================
        # STEP 5: RAISE ERROR IF CONFLICT FOUND!
        # ==========================================
        if has_conflict:
            raise ValidationError(
                f"Conflit détecté ! La salle '{self.salle.nom}' est déjà réservée ce jour-là à ce moment-là."
            )
