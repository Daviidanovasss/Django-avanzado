from rest_framework import serializers
from .models import Empleado

class EmpleadoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Empleado
        fields = ['id', 'quantity', 'donated_by', 'donated_at']
        read_only_fields = ['id', 'donated_at']

    def validate_age(self, value):
        if value is not None and value < 18:
            raise serializers.ValidationError('Age must be 18 or superior')
        return value