from rest_framework import serializers
from .models import User
from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer

# Serializer for handling user registration
class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        fields = ('id', 'username', 'email', 'password')

# Serializer for handling user profile data
class UserSerializer(serializers.ModelSerializer):
    # Custom fields to calculate and display follower/following counts
    follower_count = serializers.SerializerMethodField()
    following_count = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = [
            'id', 'username', 'email', 'bio', 'profile_picture', 
            'date_joined',
            'follower_count', 'following_count'
        ]
        read_only_fields = ['username', 'email', 'date_joined']

    # Method to calculate total followers
    def get_follower_count(self, obj):
        return obj.followers.count()

    # Method to calculate total following (using the related_name 'following')
    def get_following_count(self, obj):
        return obj.following.count()
