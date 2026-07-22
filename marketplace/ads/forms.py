from django import forms
from .models import Ad, AdImage

class AdForm(forms.ModelForm):
    class Meta:
        model = Ad
        fields = ['title', 'description', 'price', 'category']

class AdImageForm(forms.ModelForm):
    # Явно объявляем поле с поддержкой мультизагрузки
    image = forms.ImageField(
        widget=forms.ClearableFileInput(attrs={'class': 'form-control'}),
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Включаем множественный выбор файлов напрямую через виджет поля
        self.fields['image'].widget.attrs.update({'multiple': True})

    class Meta:
        model = AdImage
        fields = ['image']