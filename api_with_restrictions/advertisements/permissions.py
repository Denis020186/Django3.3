from rest_framework import permissions


class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Разрешение, позволяющее только владельцам или администраторам редактировать/удалять объект.
    """

    def has_object_permission(self, request, view, obj):
        # Администраторы могут всё
        if request.user and request.user.is_staff:
            return True

        # Разрешения на чтение разрешены для любого запроса
        if request.method in permissions.SAFE_METHODS:
            return True

        # Владельцы могут редактировать и удалять свои объекты
        return obj.creator == request.user