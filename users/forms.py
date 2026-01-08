from django import forms
from .models import User


class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name', 'mail', 'phone', 'group']
        widgets = {
            'group': forms.RadioSelect()
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if not field_name == 'group':
                field.widget.attrs.setdefault('class', 'form-control')
