from django.db import models
from django.utils import timezone
from django.contrib.auth.models import User

class LinkInfo(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    link = models.URLField()   # Better than CharField for URLs
    link_id = models.CharField(max_length=10, unique=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    

    def __str__(self):
        return self.link_id

class ClickAnalytics(models.Model):
    link = models.ForeignKey(LinkInfo, on_delete=models.CASCADE,related_name="clicks")
    timestamp = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField()
    user_agent = models.TextField()

    def __str__(self):
        return f"{self.link.link_id} - {self.timestamp}"