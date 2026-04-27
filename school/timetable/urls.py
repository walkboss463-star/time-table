from django.urls import path
from . import views
from . import dashboard_views

urlpatterns = [
    path('', views.timetable_view, name='timetable_home'),
    
    # Dashboard Routes
    path('dashboard/', dashboard_views.DashboardHomeView.as_view(), name='dashboard_home'),
    
    # Standard
    path('dashboard/standards/', dashboard_views.StandardListView.as_view(), name='dashboard_standard_list'),
    path('dashboard/standards/create/', dashboard_views.StandardCreateView.as_view(), name='dashboard_standard_create'),
    path('dashboard/standards/<int:pk>/update/', dashboard_views.StandardUpdateView.as_view(), name='dashboard_standard_update'),
    path('dashboard/standards/<int:pk>/delete/', dashboard_views.StandardDeleteView.as_view(), name='dashboard_standard_delete'),
    
    # Division
    path('dashboard/divisions/', dashboard_views.DivisionListView.as_view(), name='dashboard_division_list'),
    path('dashboard/divisions/create/', dashboard_views.DivisionCreateView.as_view(), name='dashboard_division_create'),
    path('dashboard/divisions/<int:pk>/update/', dashboard_views.DivisionUpdateView.as_view(), name='dashboard_division_update'),
    path('dashboard/divisions/<int:pk>/delete/', dashboard_views.DivisionDeleteView.as_view(), name='dashboard_division_delete'),
    
    # Subject
    path('dashboard/subjects/', dashboard_views.SubjectListView.as_view(), name='dashboard_subject_list'),
    path('dashboard/subjects/create/', dashboard_views.SubjectCreateView.as_view(), name='dashboard_subject_create'),
    path('dashboard/subjects/<int:pk>/update/', dashboard_views.SubjectUpdateView.as_view(), name='dashboard_subject_update'),
    path('dashboard/subjects/<int:pk>/delete/', dashboard_views.SubjectDeleteView.as_view(), name='dashboard_subject_delete'),
    
    # Teacher
    path('dashboard/teachers/', dashboard_views.TeacherListView.as_view(), name='dashboard_teacher_list'),
    path('dashboard/teachers/create/', dashboard_views.TeacherCreateView.as_view(), name='dashboard_teacher_create'),
    path('dashboard/teachers/<int:pk>/update/', dashboard_views.TeacherUpdateView.as_view(), name='dashboard_teacher_update'),
    path('dashboard/teachers/<int:pk>/delete/', dashboard_views.TeacherDeleteView.as_view(), name='dashboard_teacher_delete'),
    
    # Timetable
    path('dashboard/timetables/', dashboard_views.TimetableListView.as_view(), name='dashboard_timetable_list'),
    path('dashboard/timetables/create/', dashboard_views.TimetableCreateView.as_view(), name='dashboard_timetable_create'),
    path('dashboard/timetables/<int:pk>/update/', dashboard_views.TimetableUpdateView.as_view(), name='dashboard_timetable_update'),
    path('dashboard/timetables/<int:pk>/delete/', dashboard_views.TimetableDeleteView.as_view(), name='dashboard_timetable_delete'),
    
    # Site Settings
    path('dashboard/settings/', dashboard_views.SiteSettingsUpdateView.as_view(), name='dashboard_sitesettings_update'),
]
