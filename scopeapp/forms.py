from django import forms

class Registerationform(forms.Form):
    frst_name=forms.CharField()
    lst_name=forms.CharField()
    date_form=forms.DateField()
    email_form=forms.EmailField()
    phone_form=forms.CharField()
    hobie_form=forms.CharField()

