from django import forms
from .models import Enquiry

class EnquiryForm(forms.ModelForm):
    # Multiple choice fields that need special handling
    courses = forms.MultipleChoiceField(
        choices=Enquiry.COURSE_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )
    
    batch_preferred = forms.MultipleChoiceField(
        choices=Enquiry.BATCH_CHOICES,
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Enquiry
        fields = [
            'name', 'mobile', 'alternate_mobile', 'email', 'qualification', 
            'student_type', 'courses', 'batch_preferred', 'training_style',
            'training_start', 'placement', 'branch', 'reference'
        ]
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your name'}),
            'mobile': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your mobile number'}),
            'alternate_mobile': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter alternate mobile number'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Enter your email'}),
            'qualification': forms.Select(attrs={'class': 'form-select'}),
            'student_type': forms.RadioSelect(attrs={'class': 'form-check-input'}),
            'training_style': forms.RadioSelect(attrs={'class': 'form-check-input'}),
            'training_start': forms.Select(attrs={'class': 'form-select'}),
            'placement': forms.RadioSelect(attrs={'class': 'form-check-input'}),
            'branch': forms.Select(attrs={'class': 'form-select'}),
            'reference': forms.Select(attrs={'class': 'form-select'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Make fields required
        self.fields['name'].required = True
        self.fields['mobile'].required = True
        self.fields['email'].required = True
        self.fields['qualification'].required = True
        self.fields['student_type'].required = True
        self.fields['training_style'].required = True
        self.fields['training_start'].required = True
        self.fields['placement'].required = True
        self.fields['branch'].required = True
        self.fields['reference'].required = True
    
    def save(self, commit=True):
        instance = super().save(commit=False)
        
        # Handle multiple choice fields
        instance.courses = self.cleaned_data.get('courses', [])
        instance.batch_preferred = self.cleaned_data.get('batch_preferred', [])
        
        if commit:
            instance.save()
        return instance