from django import forms
from .models import Bike, Sale

class BikeForm(forms.ModelForm):
    class Meta:
        model = Bike
        fields = '__all__'


class SaleForm(forms.ModelForm):
    class Meta:
        model = Sale
        fields = '__all__'
