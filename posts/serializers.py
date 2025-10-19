from rest_framework import serializers
from .models import Post
from accounts.serializers import UserSerializer

class PostSerializer(serializers.ModelSerializer):
    # Display the username instead of the user ID for readability.
    # The 'user' field will be read-only since the API sets the creator automatically.
    username = serializers.CharField(source='user.username', read_only=True)
    
    class Meta:
        model = Post
        fields = [
            'id', 
            'user', # Included for internal linking/filtering
            'username', 
            'content', 
            'media_url', 
            'like_count', 
            'comment_count', 
            'created_at'
        ]
        # Fields that can only be set by the server, not the user in a POST request
        read_only_fields = ['user', 'like_count', 'comment_count', 'created_at', 'updated_at']
