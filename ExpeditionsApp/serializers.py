from rest_framework import serializers
from django.utils import timezone
from .models import Expedition

class ExpeditionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expedition
        fields = '__all__'
        read_only_fields = ['updated_at', 'created_at', 'reference', 'entreprise']

    def validate_date_souhaitee(self, value):
        if value and value < timezone.now().date():
            raise serializers.ValidationError("La date souhaitée ne peut pas être dans le passé.")
        return value
