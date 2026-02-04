from rest_framework import serializers
from users.models import User, Donation

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'age', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def validate_age(self, value):
        if value is not None and value < 18:
            raise serializers.ValidationError('Age must be 18 or superior')
        return value
    
class DonationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Donation
        fields = ['id', 'quantity', 'donated_by', 'donated_at']
        read_only_fields = ['id', 'donated_at']