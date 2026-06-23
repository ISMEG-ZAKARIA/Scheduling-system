from datetime import date, time

from django.core.exceptions import ValidationError
from django.test import TestCase
from django.urls import reverse

from .models import Cours, Reservation, Salle


class ReservationValidationTests(TestCase):
    def setUp(self):
        self.salle = Salle.objects.create(
            nom="Salle A101",
            capacite=30,
            equipements="Projecteur, tableau blanc",
        )
        self.cours = Cours.objects.create(
            nom="Mathématiques",
            professeur="Prof. Dupont",
            description="Cours de mathématiques avancées",
        )

    def test_rejects_end_time_before_start_time(self):
        reservation = Reservation(
            salle=self.salle,
            cours=self.cours,
            nom_cours="Mathématiques",
            professeur="Prof. Dupont",
            date=date(2026, 5, 20),
            heure_debut=time(11, 0),
            heure_fin=time(9, 0),
        )

        with self.assertRaises(ValidationError):
            reservation.clean()

    def test_rejects_overlapping_reservation_for_same_room(self):
        Reservation.objects.create(
            salle=self.salle,
            cours=self.cours,
            nom_cours="Mathématiques",
            professeur="Prof. Dupont",
            date=date(2026, 5, 20),
            heure_debut=time(9, 0),
            heure_fin=time(11, 0),
        )

        overlapping = Reservation(
            salle=self.salle,
            cours=self.cours,
            nom_cours="Physique",
            professeur="Prof. Martin",
            date=date(2026, 5, 20),
            heure_debut=time(10, 30),
            heure_fin=time(12, 0),
        )

        with self.assertRaises(ValidationError):
            overlapping.clean()

    def test_allows_adjacent_reservation_for_same_room(self):
        Reservation.objects.create(
            salle=self.salle,
            cours=self.cours,
            nom_cours="Mathématiques",
            professeur="Prof. Dupont",
            date=date(2026, 5, 20),
            heure_debut=time(9, 0),
            heure_fin=time(11, 0),
        )

        adjacent = Reservation(
            salle=self.salle,
            cours=self.cours,
            nom_cours="Physique",
            professeur="Prof. Martin",
            date=date(2026, 5, 20),
            heure_debut=time(11, 0),
            heure_fin=time(13, 0),
        )

        adjacent.clean()

    def test_rejects_unavailable_room(self):
        self.salle.etat = "non_disponible"
        self.salle.save()
        reservation = Reservation(
            salle=self.salle,
            cours=self.cours,
            nom_cours="Mathématiques",
            professeur="Prof. Dupont",
            date=date(2026, 5, 20),
            heure_debut=time(9, 0),
            heure_fin=time(11, 0),
        )

        with self.assertRaises(ValidationError):
            reservation.clean()


class AvailabilityEndpointTests(TestCase):
    def setUp(self):
        self.salle = Salle.objects.create(nom="Salle A101", capacite=30)

    def test_check_availability_returns_available_for_free_slot(self):
        response = self.client.get(
            reverse("check_availability"),
            {
                "salle": self.salle.pk,
                "date": "2026-05-20",
                "heure_debut": "09:00",
                "heure_fin": "11:00",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"available": True})
