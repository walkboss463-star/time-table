from django import forms
from .models import Standard, Division, Subject, Teacher, Timetable, SiteSettings

class StylingMixin:
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            if isinstance(field.widget, forms.CheckboxInput):
                field.widget.attrs['class'] = 'form-check-input'
            else:
                field.widget.attrs['class'] = 'form-control'

class StandardForm(StylingMixin, forms.ModelForm):
    class Meta:
        model = Standard
        fields = '__all__'

class DivisionForm(StylingMixin, forms.ModelForm):
    class Meta:
        model = Division
        fields = '__all__'

class SubjectForm(StylingMixin, forms.ModelForm):
    class Meta:
        model = Subject
        fields = '__all__'

class TeacherForm(StylingMixin, forms.ModelForm):
    class Meta:
        model = Teacher
        fields = '__all__'

class TimetableForm(StylingMixin, forms.ModelForm):
    class Meta:
        model = Timetable
        fields = '__all__'

class SiteSettingsForm(StylingMixin, forms.ModelForm):
    class Meta:
        model = SiteSettings
        fields = '__all__'
