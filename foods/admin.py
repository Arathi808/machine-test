from django.contrib import admin
from .models import Food

@admin.register(Food)
class FoodAdmin(admin.ModelAdmin):
   
    list_display = (
        'name',
        'category',
        'price',
        'food_type',
        'availability'
    )

    list_filter = (
        'category',
        'food_type',
        'availability'
    )

    search_fields = ('name',)