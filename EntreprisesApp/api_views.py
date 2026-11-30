from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Entreprise, Utilisateur
from .serializers import EntrepriseSerializer, UtilisateurSerializer

class EntrepriseViewSet(viewsets.ModelViewSet):
    queryset = Entreprise.objects.all().order_by('-created_at')
    serializer_class = EntrepriseSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['type_entreprise', 'gerant']

class UtilisateurViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Utilisateur.objects.all().order_by('-created_at')
    serializer_class = UtilisateurSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['role']
