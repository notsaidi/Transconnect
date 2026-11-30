from rest_framework import viewsets
from django_filters.rest_framework import DjangoFilterBackend
from .models import Offre
from .serializers import OffreSerializer

class OffreViewSet(viewsets.ModelViewSet):
    queryset = Offre.objects.all().order_by('-created_at')
    serializer_class = OffreSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['statut', 'expedition', 'transporteur', 'vehicule']
