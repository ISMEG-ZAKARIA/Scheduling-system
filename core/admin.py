# ==========================================
# DJANGO ADMIN - EDUCATIONAL VERSION
# ==========================================
# Django admin is a built-in interface for managing your database!
# You can register your models here to see them in the admin panel
# ==========================================

# Import Django's admin module and our models
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import Salle, Cours, Reservation, Profile


# ==========================================
# PROFILE INLINE (SHOW PROFILE WHEN EDITING USER)
# ==========================================
class ProfileInline(admin.StackedInline):
    """
    Inline admin for Profile! This shows the Profile form right on the User edit page!
    """
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile'


# ==========================================
# EXTEND USER ADMIN TO INCLUDE PROFILE
# ==========================================
class UserAdmin(BaseUserAdmin):
    """
    Extend Django's default User admin to include our Profile inline!
    """
    inlines = (ProfileInline,)


# ==========================================
# RE-REGISTER USER ADMIN WITH OUR EXTENSION
# ==========================================
admin.site.unregister(User)  # Unregister the default User admin
admin.site.register(User, UserAdmin)  # Register our extended User admin


# ==========================================
# REGISTER OTHER MODELS WITH ADMIN
# ==========================================
# Registering a model makes it appear in the Django admin interface!
# You can then add/edit/delete objects directly from the browser

# Register Salle (Room) model
admin.site.register(Salle)

# Register Cours (Course) model
admin.site.register(Cours)

# Register Reservation model (conflict detection runs automatically here too!)
admin.site.register(Reservation)

# We don't need to register Profile separately anymore - it's inline with User!
# admin.site.register(Profile)
