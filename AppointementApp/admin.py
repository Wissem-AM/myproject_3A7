from django.contrib import admin

from AccountApp.models import Doctor
from.models  import Appointement 

# Register your models here.
class DoctorPerso(admin.ModelAdmin):
   model = Doctor
 
#admin.site.register(Appointement)
@admin.register(Appointement)
class AppointementAdminPers(admin.ModelAdmin):
   #inlines = [DoctorPerso]
   list_display = ('reason', 'duration_minutes', 'status', 'appointement_date', 'created_at', 'update_at')
   list_filter = ('status', 'appointement_date')
   list_editable = ('status',)
   search_fields = ('reason',)
   list_per_page = 2
   ordering = ('appointement_date',)
   fieldsets = (
       ('Description', {
        'fields': ('reason', 'prescription', 'status',)}),
       ('Date + duration ', {
          'fields': ('appointement_date', 'duration_minutes')
          }),
       ('Patients/Doctors', {
          'fields': ('doctor', 'patient')
          }),
        ('Planification', {
          'fields': ('created_at', 'update_at')
          }),
    )
   readonly_fields = ('created_at', 'update_at')