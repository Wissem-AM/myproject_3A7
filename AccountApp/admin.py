from django.contrib import admin
from.models  import *
from AppointementApp.models import Appointement
# Register your models here.
@admin.register(Appointement)
class AppointementAdminPerso(admin.ModelAdmin):
    actions = [comfirm_appointement]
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
   
@admin.site.register(User)
#class AppointementStacked(admin.StackedInline):
class AppointementStacked(admin.TabularInline):
    model=Appointement
    extra=1
class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointementStacked,]

admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Specialty)