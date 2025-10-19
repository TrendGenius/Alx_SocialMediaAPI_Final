from django.db import models
from django.conf import settings

class Post(models.Model):
    """
    Model for social media content/posts.
    """
    # Link to the User who created the post. Deleting the user deletes all their posts (CASCADE).
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts')
    
    # Main content of the post
    content = models.TextField(max_length=500, help_text="The text content of the post.")
    
    # Optional URL field for media (e.g., image or video link)
    media_url = models.URLField(max_length=255, blank=True, null=True, 
                                help_text="Optional link to image or video media.")
    
    # Automated timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Simple counters for social interaction (we will build the Like/Comment models later)
    like_count = models.IntegerField(default=0)
    comment_count = models.IntegerField(default=0)
    
    class Meta:
        # Order posts by creation time, newest first
        ordering = ['-created_at']
        verbose_name = "Post"
        verbose_name_plural = "Posts"

    def __str__(self):
        # Display the post content truncated
        return f"Post by {self.user.username}: {self.content[:30]}..."
