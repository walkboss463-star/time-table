from django.contrib import admin
from .models import Standard, Division, Subject, Teacher, Timetable, SiteSettings

def activate_selected(modeladmin, request, queryset):
    queryset.update(is_active=True)
activate_selected.short_description = "Activate selected items"

def deactivate_selected(modeladmin, request, queryset):
    queryset.update(is_active=False)
deactivate_selected.short_description = "Deactivate selected items"


class TimetableInline(admin.TabularInline):
    model = Timetable
    extra = 1
    fields = ('division', 'subject', 'teacher', 'value', 'order', 'is_active')


@admin.register(Standard)
class StandardAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    ordering = ('display_order',)
    inlines = [TimetableInline]
    actions = [activate_selected, deactivate_selected]


@admin.register(Division)
class DivisionAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    ordering = ('display_order',)
    actions = [activate_selected, deactivate_selected]


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    ordering = ('display_order',)
    search_fields = ('name',)
    actions = [activate_selected, deactivate_selected]


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active')
    list_editable = ('is_active',)
    search_fields = ('name',)
    actions = [activate_selected, deactivate_selected]


@admin.register(Timetable)
class TimetableAdmin(admin.ModelAdmin):
    list_display = ('standard', 'division', 'subject', 'teacher', 'value', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('standard', 'division', 'is_active')
    search_fields = ('subject__name', 'teacher__name', 'value')
    ordering = ('standard__display_order', 'division__display_order', 'order')
    actions = [activate_selected, deactivate_selected]


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        if self.model.objects.exists():
            return False
        return super().has_add_permission(request)
