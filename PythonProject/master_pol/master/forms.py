from django import forms
from .models import Partner, PartnerProduct

class PartnerForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = ['name', 'type', 'CEO', 'email', 'phone', 'address', 'INU', 'reiting']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Наименование партнера'}),
            'CEO': forms.TextInput(attrs={'placeholder': 'Директор'}),
            'email': forms.EmailInput(attrs={'placeholder': 'email@example.com'}),
            'phone': forms.TextInput(attrs={'placeholder': '+7 123 456 78 90'}),
            'INU': forms.TextInput(attrs={'placeholder': 'ИНН'}),
            'reiting': forms.NumberInput(attrs={'min': 0, 'max': 10}),
        }
        labels = {
            'name': 'Наименование партнера',
            'type': 'Тип партнера',
            'CEO': 'Директор',
            'email': 'Email',
            'phone': 'Номер телефона',
            'address': 'Адрес',
            'INU': 'ИНН',
            'reiting': 'Рейтинг',
        }

class SaleForm(forms.ModelForm):
    class Meta:
        model = PartnerProduct
        fields = ['partner', 'product', 'quantity']
        widgets = {
            'quantity': forms.NumberInput(attrs={'min': 1}),
        }
        labels = {
            'partner': 'Партнер',
            'product': 'Позиция',
            'quantity': 'Количество',
        }