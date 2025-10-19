from rest_framework import viewsets, permissions
from .models import Post
from .serializers import PostSerializer
from .permissions import IsOwnerOrReadOnly # We will create this permission class

class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Custom permission to only allow owners of an object to edit it.
    Read permissions are allowed to any request.
    """
    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Write permissions are only allowed to the owner of the post.
        return obj.user == request.user

class PostViewSet(viewsets.ModelViewSet):
    """
    API endpoint that allows posts to be created, viewed, or edited.
    - List/Retrieve: Allowed to anyone (AllowAny).
    - Create: Requires authentication (IsAuthenticated).
    - Update/Delete: Requires authentication AND ownership (IsOwnerOrReadOnly).
    """
    # The queryset defines the set of data available to the ViewSet
    queryset = Post.objects.all().order_by('-created_at')
    serializer_class = PostSerializer

    def get_permissions(self):
        """
        Set permissions based on the action (e.g., read vs. write).
        """
        if self.action in ['list', 'retrieve']:
            permission_classes = [permissions.AllowAny]
        elif self.action == 'create':
            permission_classes = [permissions.IsAuthenticated]
        else:
            # For update/destroy, apply the custom permission
            permission_classes = [IsOwnerOrReadOnly]
            
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        """
        Saves the post instance and sets the current user as the owner.
        """
        # Automatically set the 'user' field to the current authenticated user
        serializer.save(user=self.request.user)
