from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import DoctorDetailView, DoctorListCreateView, LoginView, MappingDetailView, MappingListCreateView, PatientDetailView, PatientListCreateView, RegisterView

urlpatterns = [
    path("auth/register/", RegisterView.as_view()),
    path("auth/login/", LoginView.as_view()),
    path("auth/token/refresh/", TokenRefreshView.as_view()),
    path("patients/", PatientListCreateView.as_view()),
    path("patients/<int:pk>/", PatientDetailView.as_view()),
    path("doctors/", DoctorListCreateView.as_view()),
    path("doctors/<int:pk>/", DoctorDetailView.as_view()),
    path("mappings/", MappingListCreateView.as_view()),
    path("mappings/<int:pk>/", MappingDetailView.as_view()),
]
