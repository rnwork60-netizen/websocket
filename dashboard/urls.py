from django.urls import path
from dashboard.views import DashboardAPIView, dashboard_page


urlpatterns = [
    path("api/dashboard/", DashboardAPIView.as_view()),
    path("dashboard/", dashboard_page),

]
