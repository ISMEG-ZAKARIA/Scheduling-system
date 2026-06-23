# ==========================================
# DJANGO SIGNALS - EDUCATIONAL VERSION
# ==========================================
# Signals are like "event listeners" for Django!
# They run code when something happens (like a User is created)
# ==========================================

# Import necessary modules
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import Profile


# ==========================================
# SIGNAL: CREATE PROFILE WHEN USER IS CREATED
# ==========================================
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    Signal receiver: Create a Profile whenever a new User is created!
    
    What this does:
    - Listens for the 'post_save' signal from User model
    - When a new User is created (created=True), creates a Profile for them!
    """
    if created:
        # If this is a NEW User, create a Profile linked to them!
        Profile.objects.create(user=instance)


# ==========================================
# SIGNAL: SAVE PROFILE WHEN USER IS SAVED
# ==========================================
@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    """
    Signal receiver: Save the Profile whenever the User is saved!
    """
    instance.profile.save()
