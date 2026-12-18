from django import forms
from .models import Food

class FoodForm(forms.ModelForm):
    class Meta:
        model = Food

        fields = [
            'name',
            'category',
            'description',
            'price',
            'food_type',
            'availability',
        ]

        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter food name'}),
            'description': forms.Textarea(attrs={'placeholder': 'Enter food description','rows': 4}),
            'price': forms.NumberInput(attrs={'placeholder': 'Enter price','step': '0.01'}),
        }

    def clean_price(self):
        price = self.cleaned_data['price']

        if price <= 0:
            raise forms.ValidationError("Price must be greater than zero.")
        return price
   