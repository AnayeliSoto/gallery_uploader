from django.db import models

class Image(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='uploads/')
    tags = models.CharField(max_length=200, blank=True) 
    uploaded_at = models.DateTimeField(auto_now_add=True)
    uploader_session_key = models.CharField(max_length=40, blank=True)

    def __str__(self):
        return self.title


class Comment(models.Model):
    image = models.ForeignKey(Image, on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Comment on {self.image.title} at {self.created_at}"
