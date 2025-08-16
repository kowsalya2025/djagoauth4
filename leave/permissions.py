from rest_framework.permissions import BasePermission

class IsManager(BasePermission):
    """
    Custom permission to allow only managers (is_staff users) to approve/reject leaves.
    """
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.is_staff
