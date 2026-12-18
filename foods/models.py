from django.db import models
from django.core.validators import MinValueValidator
class Food(models.Model):

    CATEGORY_CHOICES = [
        ('starter', 'Starter'),
        ('main_course', 'Main Course'),
        ('dessert', 'Dessert'),
        ('beverages', 'Beverages'),
    ]
    FOOD_TYPE_CHOICES = [
        ('veg', 'Veg'),
        ('non_veg', 'Non-Veg'),
    ]
    name = models.CharField(max_length=100)
    category = models.CharField(max_length=20,choices=CATEGORY_CHOICES)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2,validators=[MinValueValidator(0.01)]
    )
    food_type = models.CharField(max_length=10,choices=FOOD_TYPE_CHOICES
    )
    availability = models.BooleanField(default=True)

    def __str__(self):
        return self.name