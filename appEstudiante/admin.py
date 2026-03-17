from django.contrib import admin
from appEstudiante.models import Estudiante
# Register your models here.
class EstudianteAdmin(admin.ModelAdmin):
    list_display = ('nombre_estudiante', 'ru_estudiante', 'anio_ingreso', 'carrera')
    search_fields = ('nombre_estudiante',)
    list_select_related = ('carrera',) # Optimiza consultas al mostrar la carrera
    autocomplete_fields = ('carrera',) # Permite buscar carreras por nombre en el admin
admin.site.register(Estudiante, EstudianteAdmin)
