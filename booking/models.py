from django.db import models

class Appointment(models.Model):

    SERVICE_CHOICES = [
        ('Haircut', 'Haircut'),
        ('Hair Wash', 'Hair Wash'),
        ('Beard Trim', 'Beard Trim'),
        ('Hair Coloring', 'Hair Coloring'),
    ]

    customer_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    service = models.CharField(
        max_length=50,
        choices=SERVICE_CHOICES
    )

    appointment_date = models.DateField()
    appointment_time = models.TimeField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.customer_name} - {self.service}"