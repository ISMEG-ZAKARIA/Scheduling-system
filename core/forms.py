# ==========================================
# DJANGO FORMS - EDUCATIONAL VERSION
# ==========================================
# Forms handle user input validation and widget customization!
# ==========================================

from django import forms
from .models import Reservation


class ReservationForm(forms.ModelForm):
    """
    Custom ModelForm for Reservation!
    
    What this form does:
    - Uses free text input for course name!
    - Uses free text input for professor name!
    - Uses better widgets for date and time fields!
    - Makes the date field use an HTML5 date picker!
    - Makes time fields use HTML5 time pickers (24-hour format)!
    """
    class Meta:
        model = Reservation
        fields = ['salle', 'nom_cours', 'professeur', 'date', 'heure_debut', 'heure_fin']
        widgets = {
            # Free text input for course name with placeholder
            'nom_cours': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ex: Analyse Mathématique S3'
                }
            ),
            # Free text input for professor name with placeholder
            'professeur': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ex: Prof. Durand'
                }
            ),
            # Use HTML5 date input (shows a date picker in browsers)
            'date': forms.DateInput(
                attrs={'type': 'date', 'class': 'form-control'},
                format='%Y-%m-%d'
            ),
            # Use HTML5 time inputs with 24-hour format (step=60 for minutes only)
            'heure_debut': forms.TimeInput(
                attrs={'type': 'time', 'class': 'form-control', 'step': 60},
                format='%H:%M'
            ),
            'heure_fin': forms.TimeInput(
                attrs={'type': 'time', 'class': 'form-control', 'step': 60},
                format='%H:%M'
            ),
        }
