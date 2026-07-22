from django.db import models
from django.contrib.auth.models import User, AbstractUser
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class UserProfile(AbstractUser):
    age = models.IntegerField(validators=[MinValueValidator(18), MaxValueValidator(70)],
                              null=True, blank=True)
    phone_number = PhoneNumberField(null=True, blank=True)
    STATUS_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner'),)
    status = models.CharField(choices=STATUS_CHOICES, default='client', max_length=20)
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.username}, {self.status}'

