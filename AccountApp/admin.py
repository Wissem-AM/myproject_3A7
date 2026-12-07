from django.contrib import admin
<<<<<<< HEAD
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
=======
from .models import *
from AppointementApp.models import Appointement
from django.contrib.auth.admin import UserAdmin
# Register your models here.
#admin.site.register(User)
@admin.register(User)
class UserAdminPero(UserAdmin):
    add_fieldsets= UserAdmin.add_fieldsets + (
        ('Informations',
          {'fields':('email','first_name','last_name')}
          ),
    )

>>>>>>> upstream/main
#class AppointementStacked(admin.StackedInline):
class AppointementStacked(admin.TabularInline):
    model=Appointement
    extra=1
class DoctorPersoClass(admin.ModelAdmin):
<<<<<<< HEAD
    inlines = [AppointementStacked,]

admin.site.register(Doctor, DoctorPersoClass)
admin.site.register(Patient)
admin.site.register(Specialty)
=======
    list_display= ('last_name', 'first_name', 'licence_number' , 'phone')
    list_filter = ('specialities',)
    search_fields = ('license_number', 'last_name', 'first_name') 
    ordering = ('last_name',)
    inlines= [AppointementStacked,]
    def save_model(self, request, obj, form, change):
        if not change:
            obj.set_password(obj.password)
        return super().save_model(request, obj,
                                   form, change)
admin.site.register(Doctor,DoctorPersoClass)
@admin.register(Patient)
class PersoPatientAdmin(admin.ModelAdmin):
    list_display= ('last_name', 'first_name' , 'phone','birth_date')
    search_fields = ('last_name', 'first_name', 'national_id') 
    ordering = ('last_name',)
    inlines= [AppointementStacked,]
class SpecialityPeroAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',) 
    ordering = ('name',)

admin.site.register(Speciality,SpecialityPeroAdmin)
>>>>>>> upstream/main
