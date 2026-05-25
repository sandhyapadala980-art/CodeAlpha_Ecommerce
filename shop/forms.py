from django.contrib.auth.forms import UserCreationForm
from django.forms import ModelForm, Textarea

from .models import Order


class SignUpForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        fields = ('username', 'first_name', 'last_name', 'email')


class CheckoutForm(ModelForm):
    class Meta:
        model = Order
        fields = ['full_name', 'email', 'phone', 'address', 'city', 'postal_code']
        widgets = {
            'address': Textarea(attrs={'rows': 4}),
        }