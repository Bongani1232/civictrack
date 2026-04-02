from django.db import models

CATEGORY_CHOICES = [
    ('water', 'Water'),
    ('roads', 'Roads'),
    ('electricity', 'Electricity'),
    ('waste', 'Waste'),
    ('other', 'Other'),
]

STATUS_CHOICES = [
    ('pending', 'Pending'),
    ('in_progress', 'In Progress'),
    ('resolved', 'Resolved'),
]

class Report(models.Model):
    reference_number = models.CharField(max_length=20, unique=True, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    description = models.TextField()
    location = models.CharField(max_length=255)
    photo = models.ImageField(upload_to='reports/', blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    anonymous = models.BooleanField(default=False)
    date_submitted = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.reference_number:
            import random
            self.reference_number = f"CR-{random.randint(1000, 9999)}"
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.reference_number} - {self.category}"
