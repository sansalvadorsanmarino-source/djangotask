from django import forms
from .models import BerryProduct

class BerryProductForm(forms.ModelForm):
    class Meta:
        model = BerryProduct
        fields = ['name', 'slug', 'description', 'weight', 'price', 'stock', 'supplier', 'categories', 'image']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'v-sahare'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'weight': forms.Select(attrs={'class': 'form-control'}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'supplier': forms.Select(attrs={'class': 'form-control'}),
            'categories': forms.SelectMultiple(attrs={'class': 'form-control'}),
        }
from .models import Order

class OrderForm(forms.ModelForm):
    class Meta:
        model = Order
        fields = ['berry', 'quantity', 'address', 'email', 'phone']
        widgets = {
            'berry': forms.HiddenInput(),
            'quantity': forms.NumberInput(attrs={'class': 'form-control', 'min': 1}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Индекс, Город, Улица, Дом, Квартира'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'example@mail.ru'}),
            'phone': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+79991234567'}),
        }

from .models import Comment

class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['author_name', 'email', 'phone', 'text']
        widgets = {
            'author_name': forms.TextInput(attrs={'placeholder': 'Иван Иванов'}),
            'email': forms.EmailInput(attrs={'placeholder': 'example@mail.ru'}),
            'phone': forms.TextInput(attrs={'placeholder': '+79991234567'}),
            'text': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Поделитесь вашим мнением...'}),
        }