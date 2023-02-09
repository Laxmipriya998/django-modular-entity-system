from django.db import models

# Create your models here.
from config.base_models import TimeStampModel

class Certification(TimeStampModel):

    name = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name