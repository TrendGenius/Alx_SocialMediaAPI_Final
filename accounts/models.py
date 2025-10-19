from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    """
    Custom user model for the social media API.
    Includes bio, profile picture, and a self-referential followers relationship.
    """
    bio = models.TextField(max_length=500, blank=True)
    profile_picture = models.URLField(max_length=200, blank=True, null=True)
    
    # ManyToMany field referencing itself for followers/following relationships.
    # 'following' is the related_name we use to access who this user follows.
    followers = models.ManyToManyField(
        'self', 
        symmetrical=False, 
        related_name='following', 
        blank=True
    )

    def __str__(self):
        return self.username
