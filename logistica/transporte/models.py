from django.db import models

class Ruta(models.Model):
    TIPO_TRANSPORTE_CHOICES = [
        ('TERRESTRE', 'Terrestre'),
        ('AEREO', 'Aéreo'),
    ]
    origen = models.CharField(max_length=100)
    destino = models.CharField(max_length=100)
    tipo_transporte = models.CharField(max_length=10, choices=TIPO_TRANSPORTE_CHOICES)
    distancia_km = models.FloatField()

    def __str__(self):
        return f'{self.origen} a {self.destino} ({self.tipo_transporte})'

class Vehiculo(models.Model):
    patente = models.CharField(max_length=10, unique=True)
    tipo_vehiculo = models.CharField(max_length=50)
    capacidad_kg = models.IntegerField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.patente} ({self.tipo_vehiculo})'

class Aeronave(models.Model):
    matricula = models.CharField(max_length=20, unique=True)
    tipo_aeronave = models.CharField(max_length=50)
    capacidad_kg = models.IntegerField()
    activo = models.BooleanField(default=True)

    def __str__(self):
        return f'{self.matricula} ({self.tipo_aeronave})'

class Conductor(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)
    licencia = models.CharField(max_length=50)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Piloto(models.Model):
    nombre = models.CharField(max_length=100)
    rut = models.CharField(max_length=12, unique=True)
    certificacion = models.CharField(max_length=100)
    activo = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre

class Despacho(models.Model):
    ESTADO_CHOICES = [
        ('PENDIENTE', 'Pendiente'),
        ('EN_RUTA', 'En Ruta'),
        ('ENTREGADO', 'Entregado'),
    ]
    fecha_despacho = models.DateField(auto_now_add=True)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='PENDIENTE')
    costo_envio = models.FloatField()
    ruta = models.ForeignKey(Ruta, on_delete=models.CASCADE, related_name='despachos')
    vehiculo = models.ForeignKey(Vehiculo, on_delete=models.SET_NULL, null=True, blank=True, related_name='despachos')
    aeronave = models.ForeignKey(Aeronave, on_delete=models.SET_NULL, null=True, blank=True, related_name='despachos')
    conductor = models.ForeignKey(Conductor, on_delete=models.SET_NULL, null=True, blank=True, related_name='despachos')
    piloto = models.ForeignKey(Piloto, on_delete=models.SET_NULL, null=True, blank=True, related_name='despachos')

    def __str__(self):
        return f'Despacho {self.id} - {self.ruta}'

    def clean(self):
        from django.core.exceptions import ValidationError
        if self.ruta.tipo_transporte == 'TERRESTRE' and self.aeronave:
            raise ValidationError('Un despacho terrestre no puede tener una aeronave asignada.')
        if self.ruta.tipo_transporte == 'AEREO' and self.vehiculo:
            raise ValidationError('Un despacho aéreo no puede tener un vehículo terrestre asignado.')
        if self.ruta.tipo_transporte == 'TERRESTRE' and not self.vehiculo:
            raise ValidationError('Un despacho terrestre debe tener un vehículo asignado.')
        if self.ruta.tipo_transporte == 'AEREO' and not self.aeronave:
            raise ValidationError('Un despacho aéreo debe tener una aeronave asignada.')