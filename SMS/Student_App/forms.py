from django import forms
from .models import Student

gender_choices = [
    ('MALE','MALE'),
    ('FEMALE','FEMALE'),
    ('OTHER','OTHER')
]

subject_choices = [
    ('PYTHON','PYTHON'),
    ('JAVA','JAVA'),
    ('C++','C++'),
    ('C','C'),
    ('RUBY','RUBY'),
    ('JAVASCRIPT','JAVASCRIPT'),
    ('PERL','PERL')
]

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'
        labels = {
            'stu_id':'STUDENT ID',
            'first_name':'FIRST NAME',
            'last_name':'LAST NAME',
            'mobile':'MOBILE NO',
            'gender':'GENDER',
            'city':'CITY',
            'address':'ADDRESS',
            'fav_subject':'FAVOURITE SUBJECT',
            'email':'EMAIL ID',
            'password':'PASSWORD',
            'eligible':'ELIGIBILITY'
        }
        widgets = {
            'stu_id':forms.NumberInput(attrs={
                'placeholder':'E.g.,101',
            }),
            'first_name':forms.TextInput(attrs={
                'placeholder':'Enter First Name'
            }),
            'last_name':forms.TextInput(attrs={
                'placeholder':'Enter Last Name'
            }),
            'mobile':forms.TextInput(attrs={
                'placeholder':'+91 **********'
            }),
            'gender':forms.RadioSelect(choices=gender_choices),
            'city':forms.TextInput(attrs={
                'placeholder':'E.g.,Mumbai'
            }),
            'address':forms.Textarea(attrs={
                'placeholder':'E.g.,Maharashtra Mumbai',
                'rows':'3'
            }),
            'fav_subject':forms.Select(choices=subject_choices),
            'email':forms.EmailInput(attrs={
                'placeholder':'youremail@gmail.com'
            }),
            'password':forms.PasswordInput(attrs={
                'type':'password'
            })
        }