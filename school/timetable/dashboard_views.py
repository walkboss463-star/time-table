from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from .models import Standard, Division, Subject, Teacher, Timetable, SiteSettings
from .forms import StandardForm, DivisionForm, SubjectForm, TeacherForm, TimetableForm, SiteSettingsForm

class DashboardHomeView(LoginRequiredMixin, TemplateView):
    template_name = 'dashboard/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['standard_count'] = Standard.objects.count()
        context['division_count'] = Division.objects.count()
        context['subject_count'] = Subject.objects.count()
        context['teacher_count'] = Teacher.objects.count()
        context['timetable_count'] = Timetable.objects.count()
        return context

# Helper to avoid repeating mixins and common properties
class DashboardBaseListView(LoginRequiredMixin, ListView):
    template_name = 'dashboard/list.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['model_name'] = self.model._meta.verbose_name.title()
        context['model_name_plural'] = self.model._meta.verbose_name_plural.title()
        context['create_url'] = f'dashboard_{self.model._meta.model_name}_create'
        context['update_url_name'] = f'dashboard_{self.model._meta.model_name}_update'
        context['delete_url_name'] = f'dashboard_{self.model._meta.model_name}_delete'
        
        # Build dynamic fields for the table
        fields = [f.name for f in self.model._meta.fields if f.name != 'id']
        context['fields'] = fields
        
        objects_data = []
        for obj in context['object_list']:
            obj_data = {'id': obj.id, 'values': [getattr(obj, field) for field in fields]}
            objects_data.append(obj_data)
        context['objects_data'] = objects_data
        
        return context

class DashboardBaseCreateView(LoginRequiredMixin, CreateView):
    template_name = 'dashboard/form.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Create {self.model._meta.verbose_name.title()}"
        context['cancel_url'] = f'dashboard_{self.model._meta.model_name}_list'
        return context
    def form_valid(self, form):
        messages.success(self.request, f"{self.model._meta.verbose_name.title()} created successfully.")
        return super().form_valid(form)

class DashboardBaseUpdateView(LoginRequiredMixin, UpdateView):
    template_name = 'dashboard/form.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Update {self.model._meta.verbose_name.title()}"
        context['cancel_url'] = f'dashboard_{self.model._meta.model_name}_list'
        return context
    def form_valid(self, form):
        messages.success(self.request, f"{self.model._meta.verbose_name.title()} updated successfully.")
        return super().form_valid(form)

class DashboardBaseDeleteView(LoginRequiredMixin, DeleteView):
    template_name = 'dashboard/confirm_delete.html'
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = f"Delete {self.model._meta.verbose_name.title()}"
        context['cancel_url'] = f'dashboard_{self.model._meta.model_name}_list'
        return context
    def form_valid(self, form):
        messages.success(self.request, f"{self.model._meta.verbose_name.title()} deleted successfully.")
        return super().form_valid(form)

# --- Standard Views ---
class StandardListView(DashboardBaseListView):
    model = Standard
class StandardCreateView(DashboardBaseCreateView):
    model = Standard
    form_class = StandardForm
    success_url = reverse_lazy('dashboard_standard_list')
class StandardUpdateView(DashboardBaseUpdateView):
    model = Standard
    form_class = StandardForm
    success_url = reverse_lazy('dashboard_standard_list')
class StandardDeleteView(DashboardBaseDeleteView):
    model = Standard
    success_url = reverse_lazy('dashboard_standard_list')

# --- Division Views ---
class DivisionListView(DashboardBaseListView):
    model = Division
class DivisionCreateView(DashboardBaseCreateView):
    model = Division
    form_class = DivisionForm
    success_url = reverse_lazy('dashboard_division_list')
class DivisionUpdateView(DashboardBaseUpdateView):
    model = Division
    form_class = DivisionForm
    success_url = reverse_lazy('dashboard_division_list')
class DivisionDeleteView(DashboardBaseDeleteView):
    model = Division
    success_url = reverse_lazy('dashboard_division_list')

# --- Subject Views ---
class SubjectListView(DashboardBaseListView):
    model = Subject
class SubjectCreateView(DashboardBaseCreateView):
    model = Subject
    form_class = SubjectForm
    success_url = reverse_lazy('dashboard_subject_list')
class SubjectUpdateView(DashboardBaseUpdateView):
    model = Subject
    form_class = SubjectForm
    success_url = reverse_lazy('dashboard_subject_list')
class SubjectDeleteView(DashboardBaseDeleteView):
    model = Subject
    success_url = reverse_lazy('dashboard_subject_list')

# --- Teacher Views ---
class TeacherListView(DashboardBaseListView):
    model = Teacher
class TeacherCreateView(DashboardBaseCreateView):
    model = Teacher
    form_class = TeacherForm
    success_url = reverse_lazy('dashboard_teacher_list')
class TeacherUpdateView(DashboardBaseUpdateView):
    model = Teacher
    form_class = TeacherForm
    success_url = reverse_lazy('dashboard_teacher_list')
class TeacherDeleteView(DashboardBaseDeleteView):
    model = Teacher
    success_url = reverse_lazy('dashboard_teacher_list')

# --- Timetable Views ---
class TimetableListView(DashboardBaseListView):
    model = Timetable
class TimetableCreateView(DashboardBaseCreateView):
    model = Timetable
    form_class = TimetableForm
    success_url = reverse_lazy('dashboard_timetable_list')
class TimetableUpdateView(DashboardBaseUpdateView):
    model = Timetable
    form_class = TimetableForm
    success_url = reverse_lazy('dashboard_timetable_list')
class TimetableDeleteView(DashboardBaseDeleteView):
    model = Timetable
    success_url = reverse_lazy('dashboard_timetable_list')

# --- Site Settings Views ---
# Site Settings is unique, typically there's only one instance.
class SiteSettingsUpdateView(LoginRequiredMixin, UpdateView):
    model = SiteSettings
    form_class = SiteSettingsForm
    template_name = 'dashboard/form.html'
    success_url = reverse_lazy('dashboard_home')
    
    def get_object(self, queryset=None):
        obj, created = SiteSettings.objects.get_or_create()
        return obj
        
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = "Update Site Settings"
        context['cancel_url'] = 'dashboard_home'
        return context
    
    def form_valid(self, form):
        messages.success(self.request, "Site Settings updated successfully.")
        return super().form_valid(form)
