from django.contrib import admin
from appFacultad.models import Facultad
from appCarrera.models import Carrera
# Register your models here.
class CarreraInline(admin.TabularInline):
    model = Carrera
    extra = 1
    can_delete = False
    show_change_link = True
    
class FacultadAdmin(admin.ModelAdmin):
    list_display = ('nombre_facultad', 'code_facultad', 'sede_facultad')
    inlines = [CarreraInline]
    
admin.site.register(Facultad, FacultadAdmin)
