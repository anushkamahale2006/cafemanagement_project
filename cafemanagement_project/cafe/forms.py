from django import forms

from .models import Cafe, MenuItem


class CafeForm(forms.ModelForm):
    class Meta:
        model = Cafe
        fields = ["name", "location", "opening_time", "closing_time"]
        widgets = {
            "opening_time": forms.TimeInput(format="%H:%M", attrs={"type": "time"}),
            "closing_time": forms.TimeInput(format="%H:%M", attrs={"type": "time"}),
        }


class MenuItemForm(forms.ModelForm):
    class Meta:
        model = MenuItem
        fields = ["name", "price"]
        widgets = {
            "price": forms.NumberInput(attrs={"min": "0", "step": "0.01"}),
        }
