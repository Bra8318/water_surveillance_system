from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import RegisterView,UserRoleView, admin_reports, admin_users
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', RegisterView.as_view(), name='register'),
    path('api/tokens/',TokenObtainPairView.as_view(),name = "token_obtain"),
    path('user/', UserRoleView.as_view(), name='user-role'),
    path('api/token/refresh/',TokenRefreshView.as_view(),name = 'token_refresh'),

    path('api/healthreports/',views.HealthReportList.as_view(),name = 'health_report_list'),
    path('api/healthreports/create/',views.HealthReportCreate.as_view(),name = 'health_report_create'),

    path('api/waterreports/',views.WaterReportList.as_view(),name = 'water_report_list'),
    path('api/waterreports/create/',views.WaterReportCreate.as_view(),name = 'water_report_create'),

    path('api/predict/',views.outbreak_prediction,name = 'predict'),

    path('reset-password/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('reset-password/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete'),

    path('admin/users/', admin_users),
    path('admin/reports/', admin_reports),


]