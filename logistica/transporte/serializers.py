from rest_framework import serializers
from .models import Ruta, Vehiculo, Aeronave, Conductor, Piloto, Despacho

class RutaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ruta
        fields = '__all__'

class VehiculoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vehiculo
        fields = '__all__'

class AeronaveSerializer(serializers.ModelSerializer):
    class Meta:
        model = Aeronave
        fields = '__all__'

class ConductorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conductor
        fields = '__all__'

class PilotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Piloto
        fields = '__all__'

class DespachoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Despacho
        fields = '__all__'

    def to_representation(self, instance):
        """
        Muestra el nombre del conductor/piloto en lugar de solo el ID.
        """
        representation = super().to_representation(instance)
        if instance.conductor:
            representation['conductor'] = ConductorSerializer(instance.conductor).data
        if instance.piloto:
            representation['piloto'] = PilotoSerializer(instance.piloto).data
        if instance.ruta:
            representation['ruta'] = RutaSerializer(instance.ruta).data
        if instance.vehiculo:
            representation['vehiculo'] = VehiculoSerializer(instance.vehiculo).data
        if instance.aeronave:
            representation['aeronave'] = AeronaveSerializer(instance.aeronave).data
        return representation
