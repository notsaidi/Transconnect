from rest_framework import permissions


class IsChargeur(permissions.BasePermission):
    """Autorise uniquement les utilisateurs dont le rôle est « chargeur »."""
    message = "Réservé aux chargeurs."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, 'role', None) == 'chargeur'
        )


class IsTransporteur(permissions.BasePermission):
    """Autorise uniquement les utilisateurs dont le rôle est « transporteur »."""
    message = "Réservé aux transporteurs."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, 'role', None) == 'transporteur'
        )


class IsOwnerEntrepriseOrAdmin(permissions.BasePermission):
    """Accès à un objet réservé à l'entreprise propriétaire (ou à un admin)."""
    message = "Vous n'êtes pas propriétaire de cette ressource."

    def has_object_permission(self, request, view, obj):
        # 1. Administrateur a toujours accès
        if getattr(request.user, 'role', None) in ['admin', 'administrateur'] or request.user.is_staff or request.user.is_superuser:
            return True

        # 2. Vérifier si l'utilisateur possède une entreprise
        user_entreprise = getattr(request.user, 'entreprise', None)
        if not user_entreprise:
            return False

        # 3. Champ propriétaire dynamique (par défaut 'entreprise', ou 'transporteur' pour Offre)
        owner_field = getattr(view, 'owner_field', 'entreprise')
        target_entreprise = getattr(obj, owner_field, None)

        return target_entreprise == user_entreprise
