from django import forms
from .models import student

class studentform(forms.ModelForm):
    class Meta:
        model=student
        fields=['name','age','email']

    def clean_age(self):
        age=self.cleaned_data.get('age')
        if age < 18:
              raise forms.ValidationError("age must be greater then 18")
        return age
