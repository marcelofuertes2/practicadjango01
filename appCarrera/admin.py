from django.contrib import admin
from appCarrera.models import Carrera
from appFacultad.models import Facultad
# Register your models here.
class CarreraAdmin(admin.ModelAdmin):
    list_display = ('nombre_carrera', 'code_carrera', 'facultad')
    search_fields = ('nombre_carrera',)

admin.site.register(Carrera, CarreraAdmin)