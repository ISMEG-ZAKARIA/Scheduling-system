import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'scheduling_app.settings')
django.setup()

from core.models import Salle, Cours, Reservation
from datetime import date, time

# Create test salles
salle1 = Salle.objects.create(nom="Salle A101", capacite=30, equipements="Projecteur, Tableau blanc")
salle2 = Salle.objects.create(nom="Salle B202", capacite=25, equipements="Projecteur, Ordinateurs")
salle3 = Salle.objects.create(nom="Salle C303", capacite=40, equipements="Projecteur, Tableau blanc, WiFi")

# Create test cours
cours1 = Cours.objects.create(nom="Mathématiques", professeur="Prof. Dupont", description="Cours de mathématiques avancées")
cours2 = Cours.objects.create(nom="Physique", professeur="Prof. Martin", description="Cours de physique générale")
cours3 = Cours.objects.create(nom="Informatique", professeur="Prof. Durand", description="Cours de programmation Python")

# Create test reservations
Reservation.objects.create(
    salle=salle1,
    cours=cours1,
    date=date(2026, 5, 20),
    heure_debut=time(9, 0),
    heure_fin=time(11, 0)
)

Reservation.objects.create(
    salle=salle2,
    cours=cours2,
    date=date(2026, 5, 20),
    heure_debut=time(11, 0),
    heure_fin=time(13, 0)
)

Reservation.objects.create(
    salle=salle3,
    cours=cours3,
    date=date(2026, 5, 21),
    heure_debut=time(14, 0),
    heure_fin=time(16, 0)
)

print("Test data created successfully!")
