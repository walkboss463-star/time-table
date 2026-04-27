from django.db import models
from django.core.exceptions import ValidationError

class Standard(models.Model):
    name = models.CharField(max_length=50, help_text="e.g., I, II, III, IV")
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.name

class Division(models.Model):
    name = models.CharField(max_length=50, help_text="e.g., A, B, C")
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.name

class Subject(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    display_order = models.IntegerField(default=0)

    class Meta:
        ordering = ['display_order']

    def __str__(self):
        return self.name

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Timetable(models.Model):
    standard = models.ForeignKey(Standard, on_delete=models.CASCADE, related_name='timetables')
    division = models.ForeignKey(Division, on_delete=models.CASCADE, related_name='timetables')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='timetables')
    teacher = models.ForeignKey(Teacher, on_delete=models.SET_NULL, null=True, blank=True, related_name='timetables')
    value = models.CharField(max_length=100, help_text="e.g., Maths Lecture, Lab")
    order = models.IntegerField(default=0, help_text="Row position")
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.standard} - {self.division} - Row {self.order}"

class SiteSettings(models.Model):
    BORDER_CHOICES = (
        ('solid', 'Solid'),
        ('dashed', 'Dashed'),
        ('notebook', 'Notebook'),
    )

    show_teacher_name = models.BooleanField(default=True)
    show_value = models.BooleanField(default=True)
    table_border_style = models.CharField(max_length=20, choices=BORDER_CHOICES, default='notebook')
    compact_mode = models.BooleanField(default=False)

    def save(self, *args, **kwargs):
        if not self.pk and SiteSettings.objects.exists():
            raise ValidationError('There can be only one SiteSettings instance.')
        return super(SiteSettings, self).save(*args, **kwargs)

    class Meta:
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return "Site Configuration"
