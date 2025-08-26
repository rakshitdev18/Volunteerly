from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Registration,Profile

class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('user_type', 'first_name', 'last_name', 'email')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ['user_type']

class ProfileAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'phone', 'state', 'city')
    search_fields = ('first_name', 'last_name', 'email')
    list_filter = ['state', 'city']


admin.site.register(Registration,RegistrationAdmin)
admin.site.register(Profile, ProfileAdmin)
