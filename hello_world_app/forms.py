from django import forms

class HelloWorldForm(forms.Form):
    name = forms.CharField(label='Your Name', max_length=100)