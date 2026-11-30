

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from config.permissions import IsChargeur, IsOwnerEntrepriseOrAdmin
from .serializers import ExpeditionSerializer
from .models import Expedition


class ExpeditionsViewSet(viewsets.ModelViewSet):
    queryset = Expedition.objects.all().order_by('-created_at')
    serializer_class = ExpeditionSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['statut', 'ville_depart', 'ville_arrivee', 'date_souhaitee']
    owner_field = 'entreprise'

    def get_permissions(self):
        if self.action == 'create':
            return [IsAuthenticated(), IsChargeur()]
        if self.action in ['update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsOwnerEntrepriseOrAdmin()]
        return [IsAuthenticated()]

    def perform_create(self, serializer):
        serializer.save(entreprise=self.request.user.entreprise)

