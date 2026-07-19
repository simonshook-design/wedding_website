from django.db import models

# Create your models here.
class RSVP(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    attending = models.BooleanField()
    guests = models.PositiveIntegerField(default=0)
    dietary_requirements = models.CharField(max_length=100, blank=True, null=True)
    dietary_requirements_other = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {'Attending' if self.attending else 'Not Attending'}"