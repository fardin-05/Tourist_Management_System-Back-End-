from django.db import models
from django.conf import settings

#Travel Guide Model
class TravelGuide(models.Model):
    GENDER_CHOICES = (
        ('Male','Male'),
        ('Female','Female'),
        ('Other','Other'),
    )

    account = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'GUIDE'}
    )

    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    nationality = models.CharField(max_length=50)
    age = models.PositiveIntegerField()
    spoken_language = models.CharField(max_length=200)
    photo = models.ImageField(upload_to='guide/photos/', blank=True, null=True)
    address = models.TextField()
    phone_number = models.CharField(max_length=20)
    experience = models.PositiveIntegerField(help_text="Experience in Years")
    state_covered = models.CharField(max_length=200)
    availability = models.BooleanField(default=True)
    per_day_rate = models.DecimalField(max_digits=8, decimal_places=2)
    resume = models.FileField(upload_to='guide/resume/', blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    medical_history = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.name
    

#Travel Model
class Traveler(models.Model):
    GENDER_CHOICES = (
        ('Male','Male'),
        ('Female','Female'),
        ('Other','Other'),
    )

    account = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'TRAVELER'}
    )

    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    dob = models.DateField()
    photo = models.ImageField(upload_to='traveler/photos/', blank=True, null=True)
    nationality = models.CharField(max_length=50)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    nid = models.ImageField(upload_to='traveler/nid/', blank=True, null=True)
    passport_number = models.CharField(max_length=30)
    passport_url = models.FileField(upload_to='traveler/passport/', blank=True, null=True)
    medical_history = models.TextField(blank=True, null=True)
    emergency_contact = models.CharField(max_length=100)
    language_preferences = models.CharField(max_length=200)
    hotel_needed = models.BooleanField(default=False)
    destination = models.CharField(max_length=100)

    travel_guide = models.ForeignKey(
        TravelGuide,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='travelers'
    )

    def __str__(self):
        return self.name
    

