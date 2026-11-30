from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Vehicule
from .serializers import VehiculeSerializer

class VehiculeViewSet(viewsets.ModelViewSet):
    queryset = Vehicule.objects.all().order_by('-created_at')
    serializer_class = VehiculeSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['type_vehicule', 'disponible', 'entreprise']
