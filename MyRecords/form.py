from django import forms
from .models import Student

class Studentform(forms.ModelForm):
	class Meta:
		model= Student
		fields= "__all__"

def clean_subject(self):
	subject = self.cleaned_data.get("subject")

	if len(subject) < 3:
		raise forms.ValidationError("Wrong Input")
	return subject