from django import forms
from .models import Student, Fee

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

    def clean_dob(self):
        dob = self.cleaned_data.get('dob')
        if dob > timezone.now().date():
            raise forms.ValidationError("DOB cannot be in the future.")
        return dob

class FeeForm(forms.ModelForm):
    class Meta:
        model = Fee
        fields = '__all__'

    def clean_amount(self):
        amount = self.cleaned_data.get('amount')
        if amount <= 0:
            raise forms.ValidationError("Amount must be greater than 0.")
        return amount