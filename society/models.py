from django.db import models
from django.conf import settings

User = settings.AUTH_USER_MODEL

class Flat(models.Model):
    block = models.CharField(max_length=10)
    flat_number = models.CharField(max_length=10)

    owner = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name="owned_flats"
    )

    def __str__(self):
        return f"{self.block}-{self.flat_number}"