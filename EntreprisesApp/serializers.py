from rest_framework import serializers
from .models import Entreprise, Utilisateur

class UtilisateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = Utilisateur
        fields = ['user_id', 'username', 'email', 'first_name', 'last_name', 'telephone', 'role', 'created_at']
        read_only_fields = ['user_id', 'created_at']

class EntrepriseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Entreprise
        fields = '__all__'
        read_only_fields = ['created_at', 'updated_at']
