from django import forms
from django.core.validators import ValidationError
from blog.models import Message


class ContactUsForm(forms.Form):
    name = forms.CharField(max_length=10, label="Name :")
    text = forms.CharField(max_length=10, label="Message :")

    def clean(self):
        name = self.cleaned_data.get("name")
        text = self.cleaned_data.get("text")
        if name == text:
            raise ValidationError("Name and Message should not be same.", code="name_text_same")


class MessageForm(forms.ModelForm):
    # title = forms.CharField(max_length=100, label="Title :")
    # text = forms.CharField(widget=forms.Textarea(), label="Message :")
    # email = forms.EmailField()
    class Meta:
        model = Message
        fields = "__all__"
        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Your Title",
            }),
            "text": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Your Message",
            }),
            "email": forms.EmailInput(attrs={
                "class": "form-control",
                "placeholder": "Your Email",
            })
        }
