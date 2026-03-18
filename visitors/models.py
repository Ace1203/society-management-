from django.db import models
from django.conf import settings
from society.models import Flat

User = settings.AUTH_USER_MODEL

class Visitor(models.Model):
    name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15)

    visiting_flat = models.ForeignKey(
        Flat,
        on_delete=models.CASCADE,
        related_name="visitors"
    )

    purpose = models.CharField(max_length=255, blank=True)

    entry_time = models.DateTimeField(auto_now_add=True)
    exit_time = models.DateTimeField(null=True, blank=True)

    entered_by = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="entered_visitors"
    )

    def __str__(self):
        return f"{self.name} -> {self.visiting_flat}"
