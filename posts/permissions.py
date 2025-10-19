from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    Read permissions are allowed to any request.
    """
    def has_object_permission(self, request, view, obj):
        # SAFE_METHODS (GET, HEAD, OPTIONS) are allowed for anyone.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions (POST, PUT, DELETE) are only allowed to the owner.
        return obj.user == request.user
