from django import forms

class URLForm(forms.Form):
    original_url = forms.URLField(
        label="Enter your long URL here:",
        widget=forms.URLInput(attrs={
            "class": "form-control",
            "placeholder": "https://www.example.com/some/really/long/link"
        })
    )