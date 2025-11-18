from django.contrib import admin
from .models import Ruta, Vehiculo, Aeronave, Conductor, Piloto, Despacho

@admin.register(Ruta)
class RutaAdmin(admin.ModelAdmin):
    list_display = ('origen', 'destino', 'tipo_transporte', 'distancia_km')
    list_filter = ('tipo_transporte',)
    search_fields = ('origen', 'destino')

@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ('patente', 'tipo_vehiculo', 'capacidad_kg', 'activo')
    list_filter = ('tipo_vehiculo', 'activo')
    search_fields = ('patente',)

@admin.register(Aeronave)
class AeronaveAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'tipo_aeronave', 'capacidad_kg', 'activo')
    list_filter = ('tipo_aeronave', 'activo')
    search_fields = ('matricula',)

@admin.register(Conductor)
class ConductorAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'rut', 'licencia', 'activo')
    search_fields = ('nombre', 'rut')
    list_filter = ('activo',)

@admin.register(Piloto)
class PilotoAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'rut', 'certificacion', 'activo')
    search_fields = ('nombre', 'rut')
    list_filter = ('activo',)

@admin.register(Despacho)
class DespachoAdmin(admin.ModelAdmin):
    list_display = ('id', 'ruta', 'estado', 'fecha_despacho', 'costo_envio')
    list_filter = ('estado', 'fecha_despacho', 'ruta__tipo_transporte')
    search_fields = ('id', 'ruta__origen', 'ruta__destino')
    autocomplete_fields = ['ruta', 'vehiculo', 'aeronave', 'conductor', 'piloto']