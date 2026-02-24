from django import forms
from .models import Education

class EducationForm(forms.ModelForm):
    class Meta:
        model = Education
        fields = "__all__"

        widgets = {
            "name":forms.TextInput(attrs={"class":"form-control",
                                          "placeholder":"Enter a full Name"}),

            "phone":forms.NumberInput(attrs={"class":"form-control",
                                           "placeholder":"Enter 10-digit PhoneNumber"}),

            "email":forms.EmailInput(attrs={"class":"form-control",
                                            "placeholder":"Enter an email-address"}),

            "date_of_birth":forms.DateInput(attrs = {"class":"form-control",
                                                     "type":"date"}),

            "gender":forms.Select(attrs={"class":"form-select"}),

            "image":forms.ClearableFileInput(attrs={"class":"form-control"}),

            "category":forms.Select(attrs={"class":"form-select"}),

            "address":forms.Textarea(attrs={"class":"form-control",
                                            "placeholder":"Enter a full Address"})

        }