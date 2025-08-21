from rest_framework import permissions


class IsActiveStuff(permissions.BasePermission):
    """
    Разрешение только для активных сотрудников.
    """

    message = "Вы не включены в группу активных сотрудников. Для доступа обратитесь к администратору."

    def has_permission(self, request, view):
        return request.user and request.user.is_staff and request.user.is_active
